# Juan Felipe Peña — ARQ / NUBE

Diapositivas: 07, 08, 09, 10.

Ensaye con sus palabras. Mantenga las distinciones entre propuesta, cálculo y evidencia.

## 07 / El valor añadido · 5:10–5:50

El laboratorio añade tres operaciones. La primera es decidir mediante una matriz ponderada. La segunda es examinar qué componentes se pueden alcanzar siguiendo las conexiones. La tercera es convertir las categorías revisadas en un plan de validación con criterios de aceptación. Ninguna consume llamadas a la IA. El valor está en dejar rastros de nuestro razonamiento: pesos, supuestos, rutas y evidencias que todavía necesitamos reunir.

En pantalla: Abrir Laboratorio y cargar la referencia Web o API con contenedores.

## 08 / Elegir con pesos · 5:50–7:00

La matriz usa cinco criterios. Cada criterio tiene un peso entre cero y cinco y cada nube recibe una valoración de uno a cinco. Calculamos la suma de peso por valoración y la dividimos por la suma de pesos. El resultado inicial es un empate porque todas las valoraciones empiezan en tres. No inventamos una nube ganadora. El equipo debe justificar los cambios. Además, retiramos un criterio por vez y recalculamos la preferencia: si cambia, sabemos que la conclusión depende de ese juicio. Esto no es benchmarking ni una estimación de precios.

En pantalla: Calcular el empate inicial. Si se cambia una valoración, llamarla explícitamente supuesto hipotético y explicar su evidencia pendiente.

## 09 / Alcance, no certeza · 7:00–7:50

La exploración del grafo sigue la dirección de las flechas y devuelve la distancia mínima en saltos. Controlamos los ciclos para no recorrerlos indefinidamente y excluimos nodos desconectados. En la referencia web, desde la API se alcanzan la base de datos y el secreto. Eso no significa que ambos fallen si cae la API: una flecha puede representar una consulta. La herramienta nos ayuda a formular preguntas sobre acoplamiento, pero no conoce redundancia, failover o configuración regional.

En pantalla: En Examinar seleccionar API en contenedor y pulsar Examinar interrupción. Mostrar los dos nodos y la advertencia de alcance conceptual.

## 10 / El 8/8 no cierra el caso · 7:50–8:50

La revisión del manual comprueba presencia de categorías. Nosotros añadimos una ruta de validación para que el puntaje no se convierta en una falsa garantía. Si aparece IAM, pedimos roles mínimos y una prueba de acceso denegado. Si hay datos gestionados, pedimos restaurar una copia. Si hay monitoreo, pedimos provocar un error controlado y observar una alerta. Las prioridades son una guía didáctica, no un diagnóstico de seguridad. El equipo debe ajustarlas al proyecto. Angelo mostrará cómo se conserva esta información fuera de la aplicación.

En pantalla: Abrir Validar. Leer una acción y su evidencia de aceptación, sin afirmar que esa prueba ya se ejecutó.

