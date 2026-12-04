# Valor agregado — Laboratorio de decisiones

El laboratorio complementa los cuatro servicios del Manual 08. No sustituye Diseñar, Plantillas, Revisar o Preguntar, y no llama a Gemini.

## 1. Matriz ponderada

Cinco criterios, pesos de 0 a 5 y juicios de 1 a 5 para Google Cloud, AWS y Azure. La puntuación es `Σ(peso × juicio) / Σ(pesos)`. Se rechazan valores vacíos, no finitos o fuera de rango, pesos todos cero y alteraciones de los criterios.

Los valores iniciales son neutrales (3 para las tres nubes). El resultado inicial es un empate, no una recomendación encubierta. La prueba de sensibilidad retira un criterio por vez, recalcula la ponderación y muestra si cambia la preferencia. No calcula probabilidades de éxito ni mide proveedores.

**Valor:** obliga a explicitar los juicios y permite discutir qué criterio sostiene la elección.

## 2. Alcance por conexiones

Búsqueda en anchura sobre un grafo dirigido. Devuelve nodos alcanzables y distancia mínima en saltos. Controla ciclos, no incluye el componente inicial como su propio impacto y excluye nodos desconectados.

**Valor:** facilita revisar las relaciones del diagrama y detectar preguntas sobre acoplamiento. Una flecha puede significar consulta, despliegue o flujo de datos; no demuestra una dependencia de ejecución ni una falla física. No se modelan redundancia, failover o configuración regional.

## 3. Plan de validación

Cada una de las ocho categorías tiene prioridad didáctica, acción y evidencia de aceptación. Una categoría presente sigue necesitando validación de configuración. Las prioridades P0–P2 deben ajustarse al contexto; no provienen de un escáner de seguridad.

**Valor:** convierte la revisión en trabajo verificable: prueba de acceso denegado, restauración de una copia, alerta ante un error y trazabilidad entre commit, CI y despliegue.

## 4. Dossier de decisiones

ZIP con informe Markdown, JSON de juicios y resultados, plan CSV, alcance CSV y diagrama PNG. Conserva supuestos del equipo, aplica el filtro parcial de datos a las notas, neutraliza fórmulas CSV y excluye el chat. Puede guardarse aparte del código de la aplicación.

**Valor:** permite defender y revisar la decisión fuera de la app, sin volver a consultar a la IA.

## Verificación

Se agregaron pruebas de neutralidad, ponderación, cambios de preferencia, sensibilidad, valores inválidos, ciclos, aislamiento del chat y exportación del dossier. La suite completa reúne 52 pruebas. Las pruebas de navegador adicionales comprueban los controles reales, la descarga y la vista móvil.
