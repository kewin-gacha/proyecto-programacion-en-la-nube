# Guion de exposición para el equipo

Duración orientativa: **10 a 12 minutos**. Es una propuesta del equipo; el JSON no fija una duración obligatoria. Todos deben hablar, mostrar algo y poder responder por qué se eligió cada componente. Usen sus propias palabras y una ejecución real; no lean como si fuera una voz en off.

## María José Zea — problema, alcance y recorrido (2–3 min)

Presentar el propósito: ayudar a diseñar y discutir una arquitectura de datos sin conocer previamente todos los servicios de cada nube. Abrir la URL real de Render; mostrar los nombres y la etiqueta Free del servicio en otra pestaña. Aclarar que la aplicación usa una API de Gemini y no el chat de consumo.

Mostrar Inicio y una plantilla en dos nubes. Explicar qué se conserva al cambiar de nube (componentes y conexiones) y qué cambia (servicios equivalentes). Indicar que la operación es local y no consume API.

Pregunta de práctica: ¿por qué no pedimos a Gemini nombres de servicios nuevos cada vez que se cambia la nube?

## Kewin Damian Gacha Guayacan — construcción e integración (2–3 min)

Mostrar la copia propia del laboratorio en Drive, las celdas ejecutadas en orden y el repositorio con los archivos descomprimidos. Explicar `gemini_cliente.py`, el esquema Pydantic y la separación entre catálogo y reglas. Mostrar un fragmento concreto, como la validación de `Arquitectura` y el descarte de conexiones inexistentes.

Describir Colab → GitHub → Docker → Render. Enseñar el Dockerfile: versiones directas fijas, usuario sin privilegios y puerto PORT. No mostrar el valor de ningún secreto.

Pregunta de práctica: ¿por qué el servicio de Render sigue abierto cuando se cierra Colab?

## Juan Felipe Peña — proyecto, decisiones y mejora (3 min)

Introducir el caso propio; si se usa ventas, decir que el escenario es ficticio y que no se cargaron datos reales. Diseñar con Gemini y leer una decisión concreta y su alternativa, sin asumir que toda respuesta es correcta. Mostrar el origen de la respuesta y el expediente descargado.

Abrir Revisar, mostrar el resultado inicial y agregar categorías justificando cada una hasta llegar a 8/8. Enseñar las dos iteraciones. Explicar que un nombre de servicio no prueba su configuración: IAM requiere roles y datos gestionados requieren política de recuperación.

Pregunta de práctica: ¿qué riesgo de producción sigue existiendo aunque la revisión dé 8/8?

## Angelo Pedroza — reto, conversación y operación (2–3 min)

Mostrar el índice vectorial en las tres nubes. Usar la pregunta sobre caída de zona para el caso de sensores y comentar críticamente la respuesta real. Comparar Render con los servicios separados de la plantilla de la app.

Mostrar un cambio visible, su commit y el Auto-Deploy. Explicar cuándo se usaría Rollback, el límite local de API y las limitaciones de Free. Terminar indicando los enlaces de repositorio, aplicación y evidencias.

Pregunta de práctica: ¿en qué se diferencia tolerar la caída de una zona de tolerar la caída de una región?

## Antes de grabar

- Probar Gemini y revisar cuota para evitar gastar llamadas durante varios ensayos.
- Preparar el caso, las preguntas y el cambio visible antes de grabar.
- Cerrar paneles con claves, correos personales y notificaciones; no abrir el ojo de los secretos.
- Capturar respuestas reales y distinguir plantillas si hay respaldo.
- Cada integrante ensaya la explicación de su parte y una pregunta de otra parte.
- Revisar el video y el audio; publicar según lo indicado por el docente y entregar el enlace en Moodle.

No se ha grabado ni publicado ningún video desde esta entrega. No sustituyan evidencias pendientes por imágenes que parezcan un despliegue que no ocurrió.
