# Registro de validación

**Actualización:** la publicación en GitHub y Render y las llamadas reales a Gemini ya se completaron. Consulte [PUBLICACION.md](PUBLICACION.md) para enlaces y evidencias; las secciones siguientes conservan el registro inicial y sus límites.

Fecha de trabajo: **3 de diciembre de 2026, America/Bogota**. Entorno de desarrollo del chat; no se usó el PC local del usuario. Las comprobaciones autenticadas externas siguen pendientes.

## Código

**38 pruebas aprobadas** con Python 3.12.14. Última ejecución de la suite: `38 passed in 10.68s`. Dependencias directas del laboratorio instaladas en un entorno virtual separado; `pip check` no encontró incompatibilidades.

Se comprobaron reconocimiento de servicios de las tres nubes; filtrado de ejemplos sensibles ficticios; reparación de categorías y conexiones; revisión vacía y 8/8; las seis plantillas en las tres nubes (18 diagramas); disposición de ciclos; límites de entrada; respuesta estructurada válida e inválida; respaldo explícito; errores sin cuerpo del proveedor; chat sin contexto, aislamiento de estados y máximo de diez preguntas; exportación ZIP, validación y ejecución del notebook descargado; clave ausente sin consumir presupuesto; cuota concurrente; error 429 y reintento de error 503.

Las llamadas a Gemini en estas pruebas son **dobles controlados**. No son evidencia de una llamada real ni de acceso al modelo gratuito.

## Notebook de construcción

`Laboratorio_Arquitecto_Equipo.ipynb`: 37 celdas, formato validado con `nbformat`. Se compilaron sus celdas Python y se comparó cada cuerpo `%%writefile` con el archivo actual de la app. El cuaderno contiene su propio código; no depende de descargar un repositorio inexistente.

No se ejecutó en una cuenta de Google Colab. La instalación del entorno de Colab, los secretos y el enlace temporal deben comprobarse allí por el equipo, en el orden de las celdas.

## Navegador

Chromium real mediante Playwright en modo headless. Prueba en escritorio 1440 × 1050 y móvil 390 × 844, sin API configurada. Se comprobó:

- Carga de Inicio y plantillas con imágenes reales.
- Selección de plantilla como contexto de Preguntar.
- Mensaje explícito de falta de clave en el chat.
- Revisión de 2/8 a 8/8 y registro de las iteraciones.
- Respaldo identificado al fallar la consulta de diseño.
- Descarga del ZIP a través del enlace servido por Gradio.
- Vista móvil sin desbordamiento horizontal de la página: 390 px de contenido en 390 px de pantalla.
- Sin errores JavaScript de página durante ese recorrido.

Evidencias: imágenes en `docs/evidencias`, descarga efectuada en `expediente-descargado.zip` y resumen de la última ejecución en `navegador.json`. No se han probado todas las combinaciones de navegador ni accesibilidad completa.

## Contenedor

Imagen basada en `python:3.12-slim` construida con las cinco dependencias fijadas. La CA del proxy de este entorno se montó solo durante la instalación con BuildKit mediante un Dockerfile temporal equivalente; no se desactivó TLS ni se guardó el certificado en la imagen o el proyecto.

Se corrigieron permisos de los archivos copiados para ejecutar como UID 10001. Se verificó el inicio del servidor, respuesta HTTP 200 y estado saludable del healthcheck. La prueba completa de navegador también se completó sobre el servicio del contenedor. Se comprobó UID 10001 y la coincidencia SHA-256 de los ocho módulos Python y el CSS frente a los archivos finales; ver `docs/evidencias/contenedor.json`. Una observación del proceso tras el recorrido mostró aproximadamente 239 MiB de RSS; no es una prueba de carga ni una garantía de consumo en Render Free.

Durante las reconstrucciones se agotó temporalmente el disco del entorno y una repetición de la suite falló al crear un temporal. Se retiraron únicamente las imágenes, contenedor y caché de construcción de este proyecto. Con espacio recuperado, las 38 pruebas volvieron a pasar. Este fallo de infraestructura no se oculta ni se confunde con una prueba de integración externa.

## Documentos

La presentación PPTX se reabrió con `python-pptx`: 11 diapositivas, textos y formas dentro del área de página. El informe DOCX se reabrió con `python-docx` y se comprobó su contenido. No se verificó su renderizado en Microsoft Office; son editables y conviene revisar saltos de línea en el equipo que se usará para exponer.

## Pendientes externos

| Comprobación | Estado |
|---|---|
| Clave de AI Studio y modelo accesible en esa cuenta | Comprobado desde Render |
| Llamada real desde Inicio, Diseñar y Preguntar | Comprobado; evidencia en `evidencias/render` |
| Laboratorio ejecutado en una copia propia de Colab/Drive | Pendiente |
| Código publicado en GitHub | Publicado; CI inicial aprobada |
| Servicio Render Free, URL y continuidad sin Colab | Publicado y probado desde URL pública |
| Auto-Deploy, caso propio y reto con respuestas reales | Pendiente |
| Video público y entrega en Moodle | Pendiente |

Las capturas de desarrollo no se presentan como evidencias de Render. Las instrucciones de entrega distinguen estos estados para evitar afirmar que una publicación o consulta ocurrió cuando no se ha realizado.
