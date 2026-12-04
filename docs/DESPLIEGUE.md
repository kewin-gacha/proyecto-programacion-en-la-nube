# De esta carpeta a una URL de Render

## 1. API de Gemini

Tener acceso al chat de Gemini no proporciona por sí solo una clave de API.

1. Entre con su cuenta Google a [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Cree o elija el proyecto y genere la clave según el flujo disponible para su cuenta.
3. Mantenga el nivel gratuito. No configure facturación, tarjetas ni upgrades para esta práctica.
4. Compruebe en AI Studio que el modelo del laboratorio, `gemini-3.5-flash-lite`, esté disponible con cuota gratuita. Si no lo está, elija uno accesible con nivel gratuito y anote su identificador exacto en `GEMINI_MODELO`. Una respuesta 404 no demuestra que la clave esté mal.
5. Guarde la clave en **Colab → Secretos → GEMINI_API_KEY**, habilitando acceso al cuaderno. No la pegue en el código o en el chat.
6. Abra `Laboratorio_Arquitecto_Equipo.ipynb`, guarde una copia en Drive y ejecute celda por celda. La prueba debe devolver una frase real de Gemini. Conserve una captura sin secretos.

Si no hay cuota gratuita disponible, detenga esa conexión y consulte al docente: no active un plan de pago. Las plantillas y reglas siguen operativas sin API.

## 2. GitHub

Cree un repositorio público `arquitecto-nube` en su cuenta. Suba **el contenido descomprimido de esta carpeta**, con `Dockerfile`, `app.py` y `requirements.txt` en la raíz. Incluya `estilo.css` y `entregables.py`: esta versión ampliada los necesita.

No suba `.env`, claves ni archivos personales. `.env.example` tiene valores vacíos y se puede incluir. No hace falta token de GitHub en la aplicación. Con Git local y acceso autenticado ya configurado:

```bash
git init
git add .
git commit -m "Publicar Arquitecto en la nube y documentación del equipo"
git branch -M main
git remote add origin https://github.com/USUARIO/arquitecto-nube.git
git push -u origin main
```

Reemplace `USUARIO`. Si el repositorio remoto ya tiene archivos, clone primero y copie el proyecto dentro; no fuerce la subida. GitHub Actions ejecuta las pruebas y construye el contenedor. Revise su estado.

## 3. Render: cuenta y servicio gratuito

1. Entre a [Render](https://dashboard.render.com/register) y cree una cuenta mediante GitHub. Esta conexión la debe confirmar el titular de la cuenta.
2. Autorice el repositorio `arquitecto-nube`.
3. Cree un **Web Service** desde ese repositorio con runtime **Docker**. También puede crear un Blueprint usando `render.yaml`.
4. Seleccione explícitamente **Free**. Si la pantalla solo ofrece opciones de pago, no confirme el servicio; consulte al docente.
5. Root directory: vacío si el proyecto está en la raíz. Dockerfile: `./Dockerfile`. Si subió una carpeta contenedora, ajuste Root directory a esa carpeta.
6. Variables de entorno: `GEMINI_API_KEY` secreta, `GEMINI_MODELO` verificado y `LIMITE_DIARIO=50`. La firma de los autores ya está incluida. No fije `PORT` si Render lo administra.
7. Cree el servicio y espere el estado de despliegue completado. Compruebe los registros sin abrir valores secretos. La app debe escuchar en `0.0.0.0:$PORT`.
8. Abra la URL **que Render asigne**. No se ha reservado ni supuesto un nombre público.

## 4. Validación externa obligatoria

- Inicio → Probar conexión: respuesta real de Gemini.
- Diseñar → proyecto propio: leer decisiones y riesgos, descargar expediente.
- Plantillas → cambiar de Google Cloud a AWS y Azure: ningún consumo de API.
- Revisar → completar las categorías hasta 8/8 y explicar qué se agregó.
- Preguntar → pregunta sobre caída de una zona, con el diseño correcto como contexto.
- Cerrar Colab y abrir la URL de Render desde el celular: el servicio debe seguir funcionando.

El plan gratuito puede suspender servicios inactivos y tiene límites; revise [la documentación vigente](https://render.com/docs/free). No se promete disponibilidad continua. Reiniciar el servicio pierde conversaciones, archivos temporales y el contador local.

## 5. Auto-Deploy y Rollback — paso 28

Cambie una frase visible del subtítulo en `app.py`, conserve los cuatro autores y confirme el cambio en GitHub. En Render, compruebe que Auto-Deploy esté habilitado para la rama de despliegue; vea el nuevo despliegue y recargue la URL. Capture el antes y después con el commit visible, sin secretos. Ubique Rollback en la lista de despliegues. Solo ejecútelo si necesita restaurar una versión; algunas opciones dependen del plan vigente.

## Diagnóstico

| Síntoma | Comprobación |
|---|---|
| Sin clave | Nombre exacto `GEMINI_API_KEY`, secreto del servidor, guardar y redesplegar |
| Error 403 | Permisos de la clave, disponibilidad de API y restricciones de cuenta |
| Error 404 | ID de modelo disponible para la cuenta, variable `GEMINI_MODELO` |
| Error 429 | Cuota real en Google; esperar, no activar pagos |
| No encuentra `app.py` | Archivos descomprimidos y Root directory correcto |
| No abre el puerto | Variable PORT de Render y enlace en `0.0.0.0` |
| Solo aparece plantilla | Leer el aviso: la consulta no se completó; no es prueba de Gemini |
| Imagen tarda o contenedor se queda sin memoria | Probar otra vez con una sola solicitud y revisar métricas antes de cambiar el plan |

Docker local en este entorno de trabajo usa un proxy con CA propia. Para verificar aquí se montó temporalmente la CA como secreto BuildKit; no se desactivó TLS ni se incorporó ese certificado a la entrega. Render usa el Dockerfile normal.
