"""Único punto de salida a Gemini. No registra prompts, respuestas ni secretos."""
import datetime
import os
import threading
import time

from google import genai
from google.genai import errors, types

MODELO = os.environ.get("GEMINI_MODELO", "gemini-3.5-flash-lite")
LIMITE_DIARIO = int(os.environ.get("LIMITE_DIARIO", "50"))
if not 1 <= LIMITE_DIARIO <= 1000:
    raise ValueError("LIMITE_DIARIO debe estar entre 1 y 1000.")
_cliente = None
_bloqueo = threading.Lock()
_contador = {"fecha": None, "usadas": 0}


class ErrorGemini(RuntimeError):
    """Mensaje seguro para la interfaz; nunca incluye el cuerpo de error del proveedor."""


def configurado():
    return bool(os.environ.get("GEMINI_API_KEY", "").strip())


def _obtener_cliente():
    global _cliente
    if not configurado():
        raise ErrorGemini("Falta configurar GEMINI_API_KEY en los secretos del servidor. Puede usar Plantillas y Revisar sin clave.")
    if _cliente is None:
        _cliente = genai.Client(api_key=os.environ["GEMINI_API_KEY"],
                               http_options=types.HttpOptions(timeout=45000))
    return _cliente


def _reiniciar_si_cambio_el_dia():
    hoy = datetime.datetime.now(datetime.timezone.utc).date()
    if _contador["fecha"] != hoy:
        _contador.update(fecha=hoy, usadas=0)


def consultas_restantes():
    with _bloqueo:
        _reiniciar_si_cambio_el_dia()
        return max(LIMITE_DIARIO - _contador["usadas"], 0)


def mensaje_seguro(error):
    return str(error) if isinstance(error, ErrorGemini) else "No se pudo completar la consulta. Revise la conexión y la configuración de Gemini."


def preguntar(contenido, esquema=None, instrucciones=None):
    # Una clave ausente no consume cuota. El presupuesto cuenta intentos al proveedor,
    # incluido el reintento: una respuesta fallida también puede consumir su cuota real.
    with _bloqueo:
        cliente = _obtener_cliente()
    opciones = {"max_output_tokens": 5000 if esquema else 900}
    if instrucciones:
        opciones["system_instruction"] = instrucciones
    if esquema is not None:
        opciones.update(response_mime_type="application/json", response_schema=esquema)
    for intento in range(2):
        with _bloqueo:
            _reiniciar_si_cambio_el_dia()
            if _contador["usadas"] >= LIMITE_DIARIO:
                raise ErrorGemini("Se agotó el límite local de intentos de hoy. Se reinicia a medianoche UTC.")
            _contador["usadas"] += 1
        try:
            respuesta = cliente.models.generate_content(model=MODELO, contents=contenido,
                config=types.GenerateContentConfig(**opciones))
            if not respuesta.text or not respuesta.text.strip():
                raise ErrorGemini("Gemini no devolvió contenido utilizable. Reformule el proyecto.")
            return respuesta
        except errors.ServerError:
            if intento:
                raise ErrorGemini("Gemini está temporalmente saturado. Intente en un minuto.") from None
            time.sleep(2)
        except errors.ClientError as error:
            mensajes = {
                400: "Gemini rechazó la solicitud. Compruebe el modelo y la compatibilidad del esquema.",
                401: "La clave de Gemini no es válida. Revísela en los secretos del servidor.",
                403: "Gemini denegó el acceso. Revise permisos y disponibilidad de la API en su cuenta.",
                404: "El modelo configurado no está disponible para esta cuenta. Revise GEMINI_MODELO en AI Studio.",
                429: "Se alcanzó una cuota de Gemini. Espere y compruebe los límites gratuitos de su cuenta.",
            }
            raise ErrorGemini(mensajes.get(error.code, "Gemini rechazó la consulta. Revise su configuración.")) from None
        except ErrorGemini:
            raise
        except Exception:
            raise ErrorGemini("No se pudo contactar a Gemini dentro del tiempo permitido. Intente de nuevo.") from None
