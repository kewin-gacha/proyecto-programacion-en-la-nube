# Kewin Damian Gacha Guayacan — ARQ / NUBE

Diapositivas: 04, 05, 06.

Ensaye con sus palabras. Mantenga las distinciones entre propuesta, cálculo y evidencia.

## 04 / Qué hace cada componente · 2:30–3:20

El navegador se comunica con Gradio dentro de un contenedor Docker en Render. Gemini es un servicio externo: recibe una descripción y devuelve una propuesta estructurada. Los nombres de servicios y las equivalencias vienen de nuestro catálogo local. Las reglas comprueban categorías y relaciones; Matplotlib produce el diagrama. El laboratorio de decisiones trabaja con código determinista y no llama a Gemini. Esta separación nos permite saber qué parte depende de una respuesta generativa y qué parte podemos repetir con el mismo resultado.

En pantalla: Recorrer las dos ramas del diagrama: Gemini y catálogo/reglas.

## 05 / Un contrato antes del dibujo · 3:20–4:10

No tratamos la respuesta del modelo como texto que deba aceptarse sin revisión. Pydantic comprueba la estructura, los tipos y los límites de la respuesta. Después normalizamos categorías con el catálogo y descartamos conexiones que apuntan a componentes inexistentes. Si la consulta falla, mostramos una plantilla identificada como respaldo, sin hacerla pasar por una respuesta de Gemini. Esto mejora la consistencia del producto, aunque no demuestra que la arquitectura sea correcta para producción. Esa revisión sigue necesitando contexto y criterio.

En pantalla: Mostrar esquemas.py y la validación en arquitecto.py si el tiempo lo permite.

## 06 / Un caso que podemos discutir · 4:10–5:10

Usamos un escenario ficticio de una cooperativa: quince puntos de atención entregan CSV y veinte analistas consultan indicadores al día siguiente. No recibimos datos de ventas reales. Gemini propuso una arquitectura de siete componentes; conservamos su respuesta y la volvimos a dibujar con la nueva identidad. La pregunta interesante no es si el diagrama se ve bien, sino cómo se dispara el lote, cómo se sabe que llegaron todos los archivos y cómo se evita duplicar una carga. Juan va a mostrar las herramientas que añadimos para discutir esas decisiones.

En pantalla: Señalar almacenamiento, función y base de datos; aclarar que no se aprovisionaron esos recursos.

