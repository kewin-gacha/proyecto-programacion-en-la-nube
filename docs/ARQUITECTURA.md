# Arquitectura técnica y decisiones

```mermaid
flowchart LR
  N["Navegador · sesión del usuario"] --> G["Gradio en Render · contenedor Docker"]
  R["Repositorio GitHub"] --> B["Render · construcción y Auto-Deploy"]
  B --> G
  S["Variable secreta GEMINI_API_KEY"] --> C["gemini_cliente.py"]
  G --> A["arquitecto.py · orquestación"]
  A --> C
  C --> API["Gemini API · servicio externo"]
  A --> V["Pydantic + reglas + catálogo local"]
  V --> D["Matplotlib · diagrama PNG"]
  V --> E["Expediente ZIP · descarga temporal"]
  D --> G
  E --> N
```

## Responsabilidades y flujos

En Diseñar, el servidor valida longitud y oculta algunos patrones sensibles. Envía una instrucción de sistema y la descripción a Gemini solicitando el esquema `Arquitectura`. La respuesta se valida con Pydantic; luego las reglas normalizan categorías, quitan componentes duplicados y descartan conexiones con extremos inexistentes. El catálogo asigna servicios por nube y el diagrama se genera localmente. Si falla la consulta o el contrato, se muestra una plantilla con origen explícito; no se mezclan sus componentes con decisiones de una respuesta incompleta.

Plantillas y Revisar no llaman a Gemini. Cambiar de nube redibuja la misma arquitectura con otra columna del catálogo. El chat envía el diseño actual y el historial permitido; Google no recuerda esas llamadas por la aplicación. El estado es `gr.State` por sesión y un nuevo diseño reinicia la conversación.

La exportación produce archivos temporales independientes. El expediente omite el chat y contiene JSON, informe, PNG, Mermaid, dos CSV y notebook. La app no modifica su código ni escribe en GitHub. Un notebook generado es material de revisión, no una rutina de despliegue.

## Decisiones técnicas

| Decisión | Alternativa | Motivo y consecuencia |
|---|---|---|
| Conservar Gradio y módulos del laboratorio | Reescribir en otro framework | Facilita explicar los pasos del manual y revisar la adaptación |
| JSON validado + reglas locales | Mostrar libremente la respuesta del modelo | Permite dibujar, traducir y descartar referencias inválidas |
| Catálogo multinube estático | Pedir equivalencias a Gemini en cada cambio | No gasta API y mantiene consistencia; exige revisión periódica del catálogo |
| Sin base de datos | Persistir cuentas, conversaciones y diseños | Menor complejidad y menos datos almacenados; la sesión se pierde al reiniciar |
| Matplotlib con bloqueo | Dibujar concurrentemente con pyplot | Evita mezclar estado global entre sesiones; serializa el dibujo |
| Agrupar ciclos del grafo | Propagar niveles sin detectar ciclos | Evita columnas artificiales al representar respuestas y flujos recíprocos |
| Un proceso y cola acotada | Varias réplicas | Adecuado al alcance académico; limita capacidad y no garantiza disponibilidad |
| API solo desde servidor | Clave en JavaScript o formulario público | La clave no viaja como parte de la interfaz entregada al navegador |

## Límites que se deben defender

- Las ocho prácticas comprueban **presencia de categorías**. Un servicio llamado IAM no prueba mínimo privilegio; Cloud SQL no prueba backups o configuración multizona; Cloud Run no demuestra tolerancia regional.
- El catálogo equipara funciones, no garantías, rendimiento o costo exacto. El texto de cobro es orientación general, sin precios ni presupuesto simulado.
- El control diario es un límite local por proceso. Reiniciar lo borra; varias réplicas tendrían contadores diferentes. La cuota y la facturación reales dependen de Google.
- No hay autenticación de usuarios. La URL pública de esta práctica permite consumir su cuota compartida. No se debe usar para datos reservados ni para una carga de producción.
- El filtro de correos, claves conocidas, asignaciones de secretos y números largos es heurístico. Puede omitir información o tapar números válidos de un proyecto. La protección principal es no ingresar información sensible.
- Instrucciones de sistema y esquema reducen respuestas fuera de alcance, pero no garantizan resistencia a todas las inyecciones ni corrección factual. El modelo no tiene herramientas para ejecutar código o consultar cuentas.
- Los archivos y el estado son efímeros. Gradio limpia su caché por antigüedad; los expedientes temporales del proceso desaparecen al reciclar el entorno y pueden ocupar espacio antes de ello. Descargue lo necesario y no use esto como almacenamiento permanente.
- La imagen se ejecuta como UID 10001, sin permisos de administrador. El proyecto no requiere acceso al PC del usuario; se construyó en el entorno de nube compartido del chat.

## Mejoras futuras, fuera de esta entrega

Autenticación, límite distribuido, persistencia con retención explícita, pruebas reales de recuperación y un catálogo versionado con fuentes por servicio. Son evoluciones razonables para producción; no requisitos que se atribuyan al docente.
