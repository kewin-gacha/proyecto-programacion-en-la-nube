# Caso de demostración y reto del Manual 08

## Caso provisional: analítica de ventas de una cooperativa

**Escenario ficticio para demostrar la herramienta.** No se recibieron registros de ventas reales. Este caso no acredita la arquitectura de un proyecto real del equipo; debe sustituirse si el docente pide uno propio.

Texto para Diseñar:

> Una cooperativa consolida cada noche archivos CSV de ventas de 15 puntos de atención. Veinte analistas consultan un tablero de indicadores al día siguiente; no se necesita procesamiento en tiempo real. Los archivos originales se conservan para reprocesar un lote fallido y los datos agregados se consultan mediante SQL. Buscamos bajo costo, permisos por rol y alertas si una carga falla. Para el prototipo utilizaremos únicamente datos ficticios.

Prioridad: **Bajo costo**. Nube inicial: **Google Cloud**. No se aprovisiona ninguno de los servicios sugeridos para demostrar esta app.

Aspectos para discutir al leer la respuesta real de Gemini:

- ¿Hace falta Spark para 15 archivos diarios? Su presencia en una plantilla no lo convierte en la opción más barata. La decisión debe partir del volumen y complejidad del lote.
- ¿Conviene una tarea programada de Cloud Run y BigQuery para un primer prototipo? Es una alternativa a estudiar, no una conclusión comprobada por estas pruebas.
- ¿Cómo se detectan duplicados, se reintenta un lote y se recuperan archivos originales? Ningún icono verifica estas políticas.
- ¿Cuál es la región, retención y volumen de consulta? Sin esos datos no se puede calcular un presupuesto defendible.

## Paso 26: iterar con las ocho comprobaciones

Para demostrar las reglas, comience en Revisar con:

```text
Cloud Run
Cloud SQL
```

El resultado local es **2/8** por categorías de cómputo gestionado y datos gestionados. Luego pruebe:

```text
Cloud Run
Cloud SQL
Secret Manager
IAM
VPC
Cloud Logging
Cloud Build
AWS Budgets
```

El resultado local es **8/8**. Se mezclan intencionalmente servicios de distintas nubes para demostrar el reconocimiento multinube. Para una propuesta ejecutable en Google Cloud sustituya `AWS Budgets` por `Cloud Billing` y explique la configuración de cada servicio.

| Agregado | Qué comprueba la regla | Qué falta comprobar de verdad |
|---|---|---|
| Secret Manager | Gestión de secretos presente | Rotación, acceso a versiones y permisos del proceso |
| IAM | Identidades y accesos presente | Roles mínimos, separación de cuentas y revisión de permisos |
| VPC | Red privada presente | Conectividad y aislamiento efectivo del servicio de datos |
| Cloud Logging | Observabilidad presente | Retención, alertas y datos que no deben registrarse |
| Cloud Build | Despliegue automático presente | Tests, aprobaciones y recuperación de versiones |
| Cloud Billing | Presupuesto presente | Umbrales y destinatarios; una alerta no es un tope de gasto |

No se debe agregar infraestructura costosa solo para aumentar el puntaje. Si algo no aplica al prototipo, documentar la decisión y preguntarle al docente cómo evidenciarlo.

## Paso 27, reto 1: índice vectorial multinube

En la plantilla RAG, el papel del índice vectorial corresponde en el **catálogo del material** a:

| Nube | Servicio del catálogo |
|---|---|
| Google Cloud | Vector Search (Agent Platform) |
| AWS | Amazon OpenSearch Service |
| Azure | Azure AI Search |

Frase para explicar con sus palabras: “Los tres servicios permiten recuperar información por similitud vectorial para aportar contexto al modelo; eso no implica que sus capacidades o sus precios sean idénticos”. Verifique nombres vigentes antes de desplegar.

## Paso 27, reto 2: caída de una zona

En Diseñar use el caso docente “sensores de cultivos” y **Alta disponibilidad**. En Preguntar envíe: “¿Qué pasaría con esta arquitectura si se cae una zona completa?”. Guarde la respuesta **real** y analícela; este documento no la simula.

Guía para contrastarla: identifique qué componentes son zonales, regionales o multirregionales; dónde se guarda el estado y cuáles son los puntos únicos de falla. Proponga colas/reintentos e idempotencia para absorber retrasos; revise replicación de datos, copias y recuperación. Defina RTO (tiempo tolerable de recuperación) y RPO (pérdida tolerable de datos). Una caída de zona es diferente de una caída de región. Probar la recuperación es necesario para sostener cualquier garantía.

## Paso 27, reto 3: esta app frente a Render

La plantilla “Esta app en la nube” descompone contenedor, construcción, registro de imágenes, secretos y logs. En Render, el servicio integra construcción de la imagen desde GitHub, ejecución del contenedor, exposición HTTPS, variables de entorno y registros. Gemini sigue siendo una API externa y GitHub sigue alojando el código. Render no equivale a haber creado IAM, VPC, backups y una arquitectura multizona en Google Cloud. En Free tampoco debemos atribuirle garantías de disponibilidad no verificadas.

Para una migración a Google Cloud podrían separarse construcción (Cloud Build), registro (Artifact Registry), ejecución (Cloud Run), secretos (Secret Manager) y logs (Cloud Logging). Esa es una comparación conceptual; no se han desplegado esos recursos ni se ha calculado su costo.

## Ejecución real en Render y lectura crítica

La prueba publicada sí utilizó Gemini. La propuesta de ventas eligió Cloud Storage, Cloud Run functions, Cloud SQL, Cloud Monitoring y Secret Manager, más dos componentes externos. El informe y el diagrama reales están en `evidencias/render/proyecto-ventas-*`. Antes de adoptarla faltaría concretar el disparador del lote, cómo se sabe que llegaron los 15 archivos, deduplicación y recuperación.

Para esa propuesta, las categorías ausentes son IAM, red privada, CI/CD y presupuestos. Agregar `IAM`, `VPC`, `Cloud Build` y `Cloud Billing` basta para completar las reglas; no hace falta añadir otro cómputo o duplicar el monitoreo para elevar el puntaje. Un puntaje máximo sigue sin demostrar que esos controles se configuraron.

También se ejecutó el caso de sensores con prioridad Alta disponibilidad y se guardó la respuesta real en `evidencias/render/reto-sensores-respuesta.txt`. La respuesta de Gemini afirma que el diseño resistiría una falla zonal, pero **esa afirmación no está demostrada**: la app no inspecciona regiones, replicación ni configuraciones. La afirmación sobre relanzar automáticamente una función en otra zona tampoco debe repetirse como garantía del proyecto. En la exposición, expliquen qué habría que verificar en cada servicio y cómo se probaría recuperación, reintentos, idempotencia, RTO y RPO. Una respuesta generada es material para revisar, no evidencia de tolerancia a fallos.
