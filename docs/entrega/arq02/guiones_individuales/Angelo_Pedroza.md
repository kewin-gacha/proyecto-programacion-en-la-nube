# Angelo Pedroza — ARQ / NUBE

Diapositivas: 11, 12, 13, 14, 15.

Ensaye con sus palabras. Mantenga las distinciones entre propuesta, cálculo y evidencia.

## 11 / Un dossier que se puede revisar · 8:50–9:40

El dossier de decisiones reúne el informe, los juicios de la matriz, el alcance, el plan de validación y el diagrama. No incluye la conversación privada. Así podemos revisar el razonamiento sin volver a consumir IA y compartir las salidas aparte del código de la aplicación. El informe es una propuesta revisable; no lo presentamos como certificación de recursos desplegados. Las notas del equipo deben contener supuestos claros y evitar información personal o reservada.

En pantalla: Descargar el dossier y mostrar los cinco archivos del ZIP. No abrir archivos personales.

## 12 / Del commit a la URL · 9:40–10:40

El código está en GitHub y el servicio corre con Docker en Render Free. Cada commit dispara la validación de GitHub Actions y el despliegue del servicio; son procesos distintos. En esta configuración Render no espera a que termine CI. El contenedor ejecuta un usuario sin privilegios y toma el puerto del entorno. La clave de Gemini está en Render, no en el repositorio. Ya demostramos un despliegue por nuevo commit y verificamos la versión desde la URL pública. Esto es independiente de que Colab siga conectado.

En pantalla: Mostrar Actions y el historial de despliegues con el commit correspondiente. No abrir Environment ni el valor de la clave.

## 13 / Demostración sin depender de la IA · 10:40–11:50

Para una demostración reproducible podemos trabajar sin llamadas a Gemini. Cargamos la referencia web, calculamos la matriz neutral, examinamos la API y abrimos el plan de validación. Después descargamos el expediente. Este recorrido prueba las mejoras que implementamos en código y evita que una cuota o una respuesta variable interrumpan la exposición. Si mostramos el diseño con Gemini, aclaramos que puede cambiar en cada consulta y lo contrastamos con las reglas y con el contexto del proyecto.

En pantalla: Recorrer los cuatro pasos indicados. Usar las capturas de respaldo si falla la conectividad.

## 14 / Construido, probado, por defender · 11:50–12:40

La entrega reúne la aplicación, el laboratorio autocontenido, pruebas de código, evidencias, presentación y guion. El equipo todavía debe ejecutar su copia de Colab, confirmar que el caso elegido corresponde a la actividad y grabar el video con participación de todos. Nuestros límites están escritos: las valoraciones son subjetivas, las rutas son conceptuales y el ocho de ocho no valida configuración. Reconocemos el código docente de base y distinguimos nuestras ampliaciones. La referencia visual se interpretó como lenguaje de diseño, sin reutilizar sus piezas gráficas.

En pantalla: Recordar la fecha de entrega confirmada en Moodle y revisar la lista de pendientes académicos.

## 15 / El criterio es del equipo · 12:40–13:10 + preguntas

La idea central es que una herramienta de IA puede ayudar a proponer, pero una arquitectura se defiende con decisiones y evidencia. Nuestro valor añadido está en poder comparar, cuestionar y conservar ese razonamiento. La aplicación queda disponible en la URL del código QR. Con eso cerramos y podemos responder preguntas sobre la separación entre IA y reglas, la matriz o las limitaciones del análisis de conexiones.

En pantalla: Mostrar QR y enlace. Para las preguntas, cada integrante responde primero por la parte que desarrolló en la exposición.

