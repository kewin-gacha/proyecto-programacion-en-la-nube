# Trazabilidad de la entrega

Se revisaron los once adjuntos. Fuentes principales: `instrucciones_clase.json`, Manual 07 Tutor, notebook de Arquitecto y Manual 08 Arquitecto. Los demás laboratorios y presentaciones aportan contexto sobre Colab → GitHub → Docker → Render, pero no sustituyen los requisitos del tema elegido.

## Qué se exige y qué se añadió

| Fuente | Requisito expreso | Implementación / evidencia |
|---|---|---|
| JSON, objetivo y arquitectura | App útil, Gemini, Colab, GitHub, Docker, Render | Código y cuaderno listos; cuentas y publicación pendientes |
| Manual 08, pasos 8–14 | Cliente, esquema, catálogo, reglas, dibujo, servicios, interfaz | Siete módulos base conservados y adaptados |
| Manual 08, pasos 18–21 | `requirements.txt`, Dockerfile y `.dockerignore` | Se incluyen los diez archivos base, más mejoras |
| Manual 08, servicios | Diseñar, seis plantillas, revisar ocho prácticas, preguntar con diez preguntas | Implementados; sin API se usa respaldo identificado |
| Manual 08, paso 26 | Proyecto propio, decisiones, diagrama y revisión 8/8 | Caso provisional y procedimiento en CASO_Y_RETO; reemplazar por proyecto real |
| Manual 08, paso 27 | Índice vectorial en tres nubes, caída de zona, comparación con Render | Material de análisis; respuesta real de Gemini pendiente |
| Manual 08, paso 28 | Cambio de subtítulo, Auto-Deploy y Rollback | Procedimiento preparado; debe evidenciarse en Render |
| JSON, seguridad y costos | Secretos, sin datos personales, planes gratuitos | Variables de entorno, errores seguros y Blueprint Free |
| JSON, exposición | Video público, todos hablan, entrega del enlace en Moodle | Guion para los cuatro autores; grabación y publicación pendientes |

Mejoras propias, no exigencias atribuidas al docente: interfaz con autoría, exportación del expediente y notebook de revisión, historial de iteraciones, validación de entrada/salida, soporte de ciclos en diagramas, errores sin cuerpo del proveedor, timeout de API, pruebas y CI.

## Resolución de diferencias entre documentos

1. El JSON sintetiza una clase común y habla de 11 pasos iniciales, 5 fases y notebooks generados del asesor. El laboratorio específico de Arquitecto tiene **28 pasos**, Parte 1 pasos 1–6 y cuatro servicios diferentes. Se usa su recorrido concreto; no se añaden quiz o lecciones del Tutor a esta app.
2. El Manual 07 enseña el despliegue y el mantenimiento, pero su rúbrica de quiz no es la de Arquitecto. El Manual 08 incluye una **rúbrica sugerida**: despliegue 25, arquitectura propia 30, reto 20, comprensión 10 y mantenimiento/seguridad 15. No se inventa otra ponderación.
3. Se conservan las versiones originales: Gradio 6.32.0, google-genai 3.6.1, Pydantic 2.14.4, Matplotlib 3.11.2 y pandas 3.1.1. Se comprobó disponibilidad e instalación.
4. Docker usa Python **3.12**, en vez de 3.11 del ejemplo, para alinear entorno de prueba y contenedor. El notebook Colab usa su Python disponible. Las dependencias transitivas no están fijadas por hash: reproducibilidad limitada a las cinco versiones directas del material.
5. El catálogo contiene **32 categorías contando Externo**: son 31 categorías de servicios más el origen externo. No es una contradicción funcional.
6. Se conserva `gemini-3.5-flash-lite` como valor del material. No se afirma que una cuenta específica tenga acceso o cuota gratuita hasta hacer una prueba autenticada. Es configurable con `GEMINI_MODELO`.
7. No se necesita token GitHub en la app: no escribe en repositorios. Los archivos generados se descargan. Si se publican en GitHub, usar otro espacio para salidas, separado del código, como indica el JSON.
8. El notebook de revisión descargado es una mejora para analizar la salida en Colab. No reemplaza el laboratorio de construcción ni despliega recursos.

Los documentos adjuntos se trataron como material de referencia. Sus textos que piden actuar como otro chat no sustituyen la solicitud del usuario ni ejecutan acciones fuera del proyecto.
