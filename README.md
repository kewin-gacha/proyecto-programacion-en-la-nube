# Arquitecto en la nube

Aplicación académica que convierte la descripción de un proyecto de datos o IA en una arquitectura revisable. Gemini propone componentes y decisiones; un catálogo local resuelve los equivalentes en Google Cloud, AWS y Azure; reglas deterministas verifican ocho categorías de buenas prácticas. La aplicación dibuja el resultado y permite discutirlo en una conversación.

**Equipo:** María José Zea · Kewin Damian Gacha Guayacan · Juan Felipe Peña · Angelo Pedroza.  
**Curso:** Computación en la Nube · Facultad de Estadística · Universidad Santo Tomás.

**Aplicación publicada:** https://arquitecto-nube.onrender.com/  
**Repositorio:** https://github.com/kewin-gacha/proyecto-programacion-en-la-nube  
**Operación y evidencias:** [PUBLICACION.md](docs/PUBLICACION.md).

![Interfaz ARQ / NUBE](docs/evidencias/arq02/01-inicio.png)

## Ejecutar

Python 3.12. No requiere una base de datos ni claves para usar las plantillas y la revisión.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Abra `http://localhost:7860`. La aplicación no carga archivos `.env` automáticamente: `.env.example` documenta la configuración. Para llamadas reales, configure `GEMINI_API_KEY` como variable del proceso, secreto de Colab o variable secreta de Render. No pegue claves en el código, terminales compartidos o capturas.

En Google Colab, abra [Laboratorio_Arquitecto_Equipo.ipynb](Laboratorio_Arquitecto_Equipo.ipynb), guarde una copia en Drive y ejecute las celdas individualmente en orden. El cuaderno contiene el código completo de esta versión.

## ARQ / NUBE — Expediente 02

La versión 2.0 incorpora una identidad editorial industrial inspirada en la referencia SL/24 aportada por el equipo. Conserva los requisitos del laboratorio y añade un **Laboratorio de decisiones**: matriz ponderada con sensibilidad, alcance por conexiones y plan de validación con evidencia de aceptación. Son cálculos locales, sin consumo de Gemini. Las valoraciones no son benchmarks y las rutas no prueban fallas reales.

- [Presentación PPTX editable](docs/entrega/arq02/Presentacion_ARQ_NUBE.pptx) y [PDF para proyectar](docs/entrega/arq02/Presentacion_ARQ_NUBE.pdf).
- [Guion para los cuatro integrantes](docs/entrega/arq02/Guion_ARQ_NUBE.md), también en [DOCX](docs/entrega/arq02/Guion_ARQ_NUBE.docx).
- [Guía visual y licencias](docs/GUIA_VISUAL_ARQ02.md) y [detalle del valor agregado](docs/VALOR_AGREGADO_ARQ02.md).
- Las fuentes TTF originales se incluyen con licencias OFL en `assets/fonts`. El PDF no requiere instalarlas; PowerPoint puede sustituirlas si no están disponibles.

Para regenerar la presentación y el guion en un entorno de diseño: instalar `requirements-design.txt`, ejecutar `python scripts/crear_recursos_arq02.py`, `python scripts/crear_presentacion_arq02.py` y `python scripts/crear_guion_arq02.py`. No se necesitan esas dependencias para servir la aplicación.

## Qué incluye

- **Diseñar:** respuesta estructurada y validada, diagrama, decisiones, alternativas, riesgos y pasos siguientes.
- **Plantillas:** web/API, lotes, sensores, ML, RAG y la aplicación misma. Cambiar de nube no consume API.
- **Revisar:** reconocimiento multinube, ocho comprobaciones de presencia y comparación de las últimas diez revisiones de la sesión.
- **Preguntar:** hasta diez preguntas por diseño, con contexto y estado separado por sesión. Una plantilla también puede convertirse en contexto.
- **Descargar expediente:** ZIP con informe Markdown, arquitectura JSON, diagrama PNG y Mermaid, equivalencias y cobro CSV y notebook de revisión para Colab.
- **Operación:** Docker sin usuario administrador, puerto `PORT`, comprobación de salud, configuración Free de Render y verificación en GitHub Actions.

Una falla de Gemini produce un aviso y una **plantilla local identificada como tal**. No se presenta como respuesta generada. El chat requiere la API; no contiene respuestas simuladas que se hagan pasar por Gemini.

## Publicar

```bash
docker build -t arquitecto-nube .
docker run --rm -p 7860:7860 --env-file .env arquitecto-nube
```

El segundo comando requiere un `.env` privado con las variables reales. Para probar sin API, omita `--env-file .env`. Para Render, siga [DESPLIEGUE.md](docs/DESPLIEGUE.md). El Blueprint [render.yaml](render.yaml) selecciona `plan: free`; también puede usar el formulario manual. No active upgrades ni facturación de Google.

## Configuración

| Variable | Predeterminado | Uso |
|---|---|---|
| `GEMINI_API_KEY` | Ausente | Clave de AI Studio, distinta de una suscripción al chat |
| `GEMINI_MODELO` | `gemini-3.5-flash-lite` | Modelo del notebook docente; comprobar acceso real en la cuenta |
| `LIMITE_DIARIO` | `50` | Tope local de intentos de API, incluidos reintentos; 1 a 1000 |
| `PORT` | `7860` | Puerto del servidor; Render lo proporciona |
| `AUTORES` | Los cuatro integrantes | Firma del encabezado |

El contador es **por proceso, en memoria y por fecha UTC**. Se pierde al reiniciar y no suma réplicas; no representa la cuota de Google ni un control de gasto. No se ha activado facturación. La disponibilidad y gratuidad de un modelo deben comprobarse en AI Studio.

## Comprobar

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

Las pruebas de Gemini usan dobles controlados y no consumen API. La verificación del navegador es adicional: con Playwright y Chromium instalados y la app ejecutándose, use `python scripts/verificar_interfaz.py`. El script usa `/usr/bin/chromium` y comprueba la versión sin clave; adapte el ejecutable si trabaja en otro sistema.

El estado preciso de las pruebas y de los pasos externos está en [VALIDACION.md](docs/VALIDACION.md).

## Cómo se organiza

| Archivo | Responsabilidad |
|---|---|
| `app.py`, `estilo.css` | Interfaz y tema |
| `arquitecto.py` | Flujos de diseño, revisión, plantillas y conversación |
| `gemini_cliente.py` | Clave, límites, tiempos de espera y errores seguros |
| `esquemas.py` | Contrato Pydantic de la respuesta |
| `catalogo.py` | Categorías, servicios, plantillas, casos y ocho prácticas |
| `reglas.py` | Normalización, saneamiento, tablas y verificaciones sin IA |
| `dibujo.py` | PNG y disposición del grafo, incluidos ciclos |
| `entregables.py` | Exportación del expediente |
| `decisiones.py`, `laboratorio.py` | Matriz, sensibilidad, alcance del grafo, plan y dossier de decisiones |

## Alcance, atribución y entrega

El desarrollo parte de los archivos `%%writefile` del **Laboratorio_Arquitecto_Nube(1).ipynb** y del **Manual 08**, proporcionados por el docente Iván Darío Ladino Vega. No se presenta ese código base como una creación original del equipo. Las adaptaciones están descritas en [REQUISITOS.md](docs/REQUISITOS.md).

Los servicios del catálogo proceden del material docente. Son equivalencias funcionales aproximadas; no se ha consultado la web para certificar cada nombre o tarifa actual. La app no crea recursos, no lee cuentas de nube y no consulta fuentes de internet. Los diagramas no son despliegues y **8/8 no certifica seguridad ni alta disponibilidad**. El filtro de datos personales es parcial: no introduzca información reservada.

Documentos de entrega: [caso y reto](docs/CASO_Y_RETO.md), [guion del video](docs/GUION_VIDEO.md), [arquitectura técnica](docs/ARQUITECTURA.md) y [lista de evidencias](docs/ENTREGA.md). Las capturas locales acreditan pruebas locales. Las nuevas evidencias en `docs/evidencias/render` corresponden al servicio publicado y se detallan en `docs/PUBLICACION.md`. La ejecución en Colab, el caso propio definitivo y la grabación del video requieren participación del equipo.
