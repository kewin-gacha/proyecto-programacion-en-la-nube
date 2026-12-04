# ARQ / NUBE — Guion de exposición

Duración propuesta: 12–15 minutos más preguntas. El docente no fijó una duración obligatoria en los materiales revisados.

## Reparto

| Integrante | Diapositivas | Enfoque |
|---|---|---|
| María José Zea | 01–03 | Problema, propósito y experiencia de uso |
| Kewin Damian Gacha Guayacan | 04–06 | Integración, contrato y caso |
| Juan Felipe Peña | 07–10 | Matriz, alcance y plan de validación |
| Angelo Pedroza | 11–15 | Dossier, operación, demo y cierre |

Los textos son una base para ensayar. Mantengan las afirmaciones técnicas y exprésenlas con sus palabras; no es necesario leer literalmente.

## 01 / Arquitecto en la nube

**María José Zea · 0:00–0:50**

Somos María José Zea, Kewin Damian Gacha Guayacan, Juan Felipe Peña y Angelo Pedroza. Nuestro proyecto se llama Arquitecto en la nube. Partimos del laboratorio del profesor Iván Darío Ladino Vega y lo ampliamos para resolver un problema concreto: no basta con pedirle a una IA que dibuje una solución. Necesitamos entender por qué propone cada servicio, qué alternativa existe y qué evidencia falta. Por eso organizamos la herramienta como un expediente: una propuesta que se puede revisar, comparar y defender.

**En pantalla:** Mostrar la portada. No abrir paneles de secretos.

## 02 / Un diagrama no es una decisión

**María José Zea · 0:50–1:40**

Un diagrama puede verse convincente y aun así dejar preguntas sin respuesta. ¿Por qué elegimos ese proveedor? ¿Qué ocurre si un componente se interrumpe? ¿Poner IAM en una lista significa que los permisos están bien configurados? Nuestro punto de partida fue separar esas preguntas. La IA ayuda a proponer, el código permite comprobar reglas reproducibles y el equipo conserva la responsabilidad de decidir. El resultado no pretende certificar una infraestructura que no ha inspeccionado.

**En pantalla:** Señalar las tres preguntas del panel lateral; explicar la diferencia entre propuesta y evidencia.

## 03 / Una interfaz para trabajar

**María José Zea · 1:40–2:30**

La aplicación tiene una identidad industrial que organiza la lectura: naranja para señalar acciones, negro para la estructura y papel claro para revisar información. Los números tres, seis y ocho corresponden al catálogo: tres nubes, seis referencias y ocho controles de presencia. No son indicadores de rendimiento. Conservamos las funciones del manual y añadimos el Laboratorio de decisiones. Los botones de entrada llevan a operaciones reales y la interfaz también funciona en tema oscuro y en móvil. Kewin va a explicar cómo se conecta todo por dentro.

**En pantalla:** Abrir brevemente Inicio y ubicar Diseñar, Plantillas y Laboratorio.

## 04 / Qué hace cada componente

**Kewin Damian Gacha Guayacan · 2:30–3:20**

El navegador se comunica con Gradio dentro de un contenedor Docker en Render. Gemini es un servicio externo: recibe una descripción y devuelve una propuesta estructurada. Los nombres de servicios y las equivalencias vienen de nuestro catálogo local. Las reglas comprueban categorías y relaciones; Matplotlib produce el diagrama. El laboratorio de decisiones trabaja con código determinista y no llama a Gemini. Esta separación nos permite saber qué parte depende de una respuesta generativa y qué parte podemos repetir con el mismo resultado.

**En pantalla:** Recorrer las dos ramas del diagrama: Gemini y catálogo/reglas.

## 05 / Un contrato antes del dibujo

**Kewin Damian Gacha Guayacan · 3:20–4:10**

No tratamos la respuesta del modelo como texto que deba aceptarse sin revisión. Pydantic comprueba la estructura, los tipos y los límites de la respuesta. Después normalizamos categorías con el catálogo y descartamos conexiones que apuntan a componentes inexistentes. Si la consulta falla, mostramos una plantilla identificada como respaldo, sin hacerla pasar por una respuesta de Gemini. Esto mejora la consistencia del producto, aunque no demuestra que la arquitectura sea correcta para producción. Esa revisión sigue necesitando contexto y criterio.

**En pantalla:** Mostrar esquemas.py y la validación en arquitecto.py si el tiempo lo permite.

## 06 / Un caso que podemos discutir

**Kewin Damian Gacha Guayacan · 4:10–5:10**

Usamos un escenario ficticio de una cooperativa: quince puntos de atención entregan CSV y veinte analistas consultan indicadores al día siguiente. No recibimos datos de ventas reales. Gemini propuso una arquitectura de siete componentes; conservamos su respuesta y la volvimos a dibujar con la nueva identidad. La pregunta interesante no es si el diagrama se ve bien, sino cómo se dispara el lote, cómo se sabe que llegaron todos los archivos y cómo se evita duplicar una carga. Juan va a mostrar las herramientas que añadimos para discutir esas decisiones.

**En pantalla:** Señalar almacenamiento, función y base de datos; aclarar que no se aprovisionaron esos recursos.

## 07 / El valor añadido

**Juan Felipe Peña · 5:10–5:50**

El laboratorio añade tres operaciones. La primera es decidir mediante una matriz ponderada. La segunda es examinar qué componentes se pueden alcanzar siguiendo las conexiones. La tercera es convertir las categorías revisadas en un plan de validación con criterios de aceptación. Ninguna consume llamadas a la IA. El valor está en dejar rastros de nuestro razonamiento: pesos, supuestos, rutas y evidencias que todavía necesitamos reunir.

**En pantalla:** Abrir Laboratorio y cargar la referencia Web o API con contenedores.

## 08 / Elegir con pesos

**Juan Felipe Peña · 5:50–7:00**

La matriz usa cinco criterios. Cada criterio tiene un peso entre cero y cinco y cada nube recibe una valoración de uno a cinco. Calculamos la suma de peso por valoración y la dividimos por la suma de pesos. El resultado inicial es un empate porque todas las valoraciones empiezan en tres. No inventamos una nube ganadora. El equipo debe justificar los cambios. Además, retiramos un criterio por vez y recalculamos la preferencia: si cambia, sabemos que la conclusión depende de ese juicio. Esto no es benchmarking ni una estimación de precios.

**En pantalla:** Calcular el empate inicial. Si se cambia una valoración, llamarla explícitamente supuesto hipotético y explicar su evidencia pendiente.

## 09 / Alcance, no certeza

**Juan Felipe Peña · 7:00–7:50**

La exploración del grafo sigue la dirección de las flechas y devuelve la distancia mínima en saltos. Controlamos los ciclos para no recorrerlos indefinidamente y excluimos nodos desconectados. En la referencia web, desde la API se alcanzan la base de datos y el secreto. Eso no significa que ambos fallen si cae la API: una flecha puede representar una consulta. La herramienta nos ayuda a formular preguntas sobre acoplamiento, pero no conoce redundancia, failover o configuración regional.

**En pantalla:** En Examinar seleccionar API en contenedor y pulsar Examinar interrupción. Mostrar los dos nodos y la advertencia de alcance conceptual.

## 10 / El 8/8 no cierra el caso

**Juan Felipe Peña · 7:50–8:50**

La revisión del manual comprueba presencia de categorías. Nosotros añadimos una ruta de validación para que el puntaje no se convierta en una falsa garantía. Si aparece IAM, pedimos roles mínimos y una prueba de acceso denegado. Si hay datos gestionados, pedimos restaurar una copia. Si hay monitoreo, pedimos provocar un error controlado y observar una alerta. Las prioridades son una guía didáctica, no un diagnóstico de seguridad. El equipo debe ajustarlas al proyecto. Angelo mostrará cómo se conserva esta información fuera de la aplicación.

**En pantalla:** Abrir Validar. Leer una acción y su evidencia de aceptación, sin afirmar que esa prueba ya se ejecutó.

## 11 / Un dossier que se puede revisar

**Angelo Pedroza · 8:50–9:40**

El dossier de decisiones reúne el informe, los juicios de la matriz, el alcance, el plan de validación y el diagrama. No incluye la conversación privada. Así podemos revisar el razonamiento sin volver a consumir IA y compartir las salidas aparte del código de la aplicación. El informe es una propuesta revisable; no lo presentamos como certificación de recursos desplegados. Las notas del equipo deben contener supuestos claros y evitar información personal o reservada.

**En pantalla:** Descargar el dossier y mostrar los cinco archivos del ZIP. No abrir archivos personales.

## 12 / Del commit a la URL

**Angelo Pedroza · 9:40–10:40**

El código está en GitHub y el servicio corre con Docker en Render Free. Cada commit dispara la validación de GitHub Actions y el despliegue del servicio; son procesos distintos. En esta configuración Render no espera a que termine CI. El contenedor ejecuta un usuario sin privilegios y toma el puerto del entorno. La clave de Gemini está en Render, no en el repositorio. Ya demostramos un despliegue por nuevo commit y verificamos la versión desde la URL pública. Esto es independiente de que Colab siga conectado.

**En pantalla:** Mostrar Actions y el historial de despliegues con el commit correspondiente. No abrir Environment ni el valor de la clave.

## 13 / Demostración sin depender de la IA

**Angelo Pedroza · 10:40–11:50**

Para una demostración reproducible podemos trabajar sin llamadas a Gemini. Cargamos la referencia web, calculamos la matriz neutral, examinamos la API y abrimos el plan de validación. Después descargamos el expediente. Este recorrido prueba las mejoras que implementamos en código y evita que una cuota o una respuesta variable interrumpan la exposición. Si mostramos el diseño con Gemini, aclaramos que puede cambiar en cada consulta y lo contrastamos con las reglas y con el contexto del proyecto.

**En pantalla:** Recorrer los cuatro pasos indicados. Usar las capturas de respaldo si falla la conectividad.

## 14 / Construido, probado, por defender

**Angelo Pedroza · 11:50–12:40**

La entrega reúne la aplicación, el laboratorio autocontenido, pruebas de código, evidencias, presentación y guion. El equipo todavía debe ejecutar su copia de Colab, confirmar que el caso elegido corresponde a la actividad y grabar el video con participación de todos. Nuestros límites están escritos: las valoraciones son subjetivas, las rutas son conceptuales y el ocho de ocho no valida configuración. Reconocemos el código docente de base y distinguimos nuestras ampliaciones. La referencia visual se interpretó como lenguaje de diseño, sin reutilizar sus piezas gráficas.

**En pantalla:** Recordar la fecha de entrega confirmada en Moodle y revisar la lista de pendientes académicos.

## 15 / El criterio es del equipo

**Angelo Pedroza · 12:40–13:10 + preguntas**

La idea central es que una herramienta de IA puede ayudar a proponer, pero una arquitectura se defiende con decisiones y evidencia. Nuestro valor añadido está en poder comparar, cuestionar y conservar ese razonamiento. La aplicación queda disponible en la URL del código QR. Con eso cerramos y podemos responder preguntas sobre la separación entre IA y reglas, la matriz o las limitaciones del análisis de conexiones.

**En pantalla:** Mostrar QR y enlace. Para las preguntas, cada integrante responde primero por la parte que desarrolló en la exposición.

## Preguntas para ensayar

**¿Qué hace la IA y qué no?**
Gemini propone la estructura y responde al chat. El catálogo, las reglas, los diagramas y el Laboratorio trabajan localmente. La app no consulta ni configura cuentas de nube.

**¿Por qué no recomendar una nube automáticamente?**
La matriz recoge juicios del equipo y empieza en empate. Una preferencia solo tiene sentido con pesos y valoraciones justificados; no representa un benchmark.

**¿Qué significa retirar un criterio?**
Se recalcula la media ponderada sin esa fila. Sirve para detectar dependencia de un juicio; no produce una probabilidad de éxito.

**¿La interrupción simulada prueba una falla?**
No. Se sigue un grafo dirigido. Una conexión puede ser una consulta o un despliegue, y no demuestra dependencia de ejecución, ausencia de redundancia ni impacto físico.

**¿Un 8/8 significa que es seguro?**
No. Es presencia de categorías. La configuración requiere pruebas: acceso denegado, restauración, alertas y trazabilidad.

**¿El ejemplo usa ventas reales?**
No. Es un escenario ficticio. La respuesta real de Gemini se conservó como propuesta para discutir; no se implementó esa infraestructura de ventas.

**¿Por qué puede seguir funcionando sin Colab?**
Render ejecuta el contenedor desde el código de GitHub. Colab es un entorno de construcción y prueba, no el proceso que sirve la URL pública.

**¿Qué falta para producción?**
Autenticación, control distribuido de cuota, persistencia con retención y pruebas de configuración y recuperación, según el contexto. El contador actual es por proceso y se reinicia al reciclarlo.

**¿Qué aportó el equipo?**
La identidad y diagramas, el Laboratorio ponderado con sensibilidad, el alcance del grafo, el plan con evidencias, el dossier, la validación y la documentación. Se reconoce expresamente la base docente.

## Preparación de la demo

1. Abrir la URL antes de grabar: Render Free puede arrancar con demora tras inactividad.
2. Para un recorrido estable, cargar la referencia Web o API con contenedores en Laboratorio.
3. Calcular la matriz neutral, examinar API en contenedor, revisar el plan y descargar el dossier.
4. Si cambian puntuaciones, identificar los valores como juicios hipotéticos y no como mediciones.
5. Preparar las capturas y el PDF como respaldo. El dossier y la matriz no requieren API.
6. Mantener cerrados Environment, AI Studio, notificaciones y archivos personales.
7. Grabar a los cuatro, revisar el audio y entregar los enlaces según Moodle.

## Pendientes académicos

Ejecutar y guardar la copia propia en Colab, confirmar el caso definitivo, tomar la captura Free sin secretos, grabar/publicar el video y entregar en Moodle. Estas acciones no se sustituyen por el guion ni por las pruebas automatizadas.
