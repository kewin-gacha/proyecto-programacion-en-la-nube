# Publicación y pruebas reales

Verificación: **3 de diciembre de 2026, America/Bogota**. El servicio se creó y probó en la cuenta del equipo.

| Recurso | Enlace o configuración |
|---|---|
| Aplicación | https://arquitecto-nube.onrender.com/ |
| Código | https://github.com/kewin-gacha/proyecto-programacion-en-la-nube |
| CI | https://github.com/kewin-gacha/proyecto-programacion-en-la-nube/actions |
| Servicio Render | https://dashboard.render.com/web/srv-dc93pnrrjlhs73b5h5jg |
| Configuración | Docker, rama `main`, región Virginia, compute plan `free`, una instancia |
| Auto-Deploy | Activado: `autoDeploy=yes`, trigger `commit` |
| Modelo comprobado | `gemini-3.5-flash-lite` |
| Clave de API | Guardada por el titular directamente en Render; no se copió al repositorio ni al chat |

## Resultados comprobados

1. El primer despliegue `dep-dc93pobrjlhs73b5h71g` quedó `live` con el commit `149d3d68d4f5588b3666a5047c1f9434958f29be`.
2. GitHub Actions completó con éxito las pruebas y la construcción Docker: [ejecución inicial](https://github.com/kewin-gacha/proyecto-programacion-en-la-nube/actions/runs/47264376661).
3. El despliegue de configuración `dep-dc93qjdg1s2s73a9cn6g` quedó `live` al guardar la clave.
4. **Gemini real respondió** desde el botón de conexión. No se usó una respuesta de prueba para esa evidencia.
5. El caso ficticio de ventas produjo una respuesta estructurada real titulada “Arquitectura de procesamiento nocturno de ventas para cooperativa”, con siete componentes. Se descargó su ZIP y se verificó `origen=gemini`.
6. Se revisó la lista de servicios de esa propuesta y se agregaron categorías hasta obtener **8/8 por presencia**. Es necesario justificar las adiciones; no se aprovisionó esa infraestructura.
7. El chat respondió una pregunta sobre alternativas más sencillas para archivos pequeños, manteniendo el diseño como contexto.
8. Plantillas, revisión y descarga se comprobaron en la URL pública mediante Chromium. No dependen de mantener Colab abierto.

Las evidencias están en `docs/evidencias/render`: capturas, respuesta de conexión, informe, diagrama, ZIP real del caso y resultado del flujo. Los textos y datos del ejemplo son ficticios.

## Paso 28: mantenimiento

El cambio visible de mantenimiento añade **“Proyecto académico · Equipo USTA · versión 1.2”** al pie de página de `app.py`. Se conserva la firma de los cuatro autores. El laboratorio autocontenido se regenera para contener el mismo código.

Después de subir el cambio, consulte el despliegue con trigger `new_commit` / Auto-Deploy en Render y compruebe el pie de página en la URL pública. El historial permite ubicar Rollback; no es necesario ejecutarlo para mantener esta versión. Los resultados finales de esa comprobación se incluyen en la entrega descargable.

## Qué todavía debe hacer el equipo

- Ejecutar el notebook propio en Colab, guardar copia en Drive y tomar las evidencias de ese entorno. La validación en Python, CI y Docker no reemplaza ese paso académico.
- Confirmar que el caso ficticio de ventas sirve para la actividad o sustituirlo por un proyecto propio real sin datos personales.
- Revisar y explicar las decisiones y los riesgos; una respuesta de Gemini puede ser discutible o incompleta.
- Tomar en Render la captura de la etiqueta **Free**, sin mostrar valores secretos.
- Grabar el video con los cuatro integrantes, publicarlo según lo pedido y entregar los enlaces en Moodle.

El plan Free puede suspenderse por inactividad; la cuota de Google y el contador local de la app son controles distintos. No se activaron upgrades ni facturación desde este trabajo. No se verificaron todas las configuraciones de la cuenta de Google.

## Corrección visual 1.3

Se corrigió la mezcla de fondos claros fijos y texto del tema oscuro. Las superficies, tablas, pestañas y textos usan ahora la paleta del tema activo. Se ajustaron botones y textos secundarios para alcanzar contraste de lectura. La prueba automatizada comprobó 216 combinaciones en cinco pestañas y dos temas, con vistas de 1440 y 390 px. El indicador de conexión ya refleja una verificación exitosa en la sesión. Las capturas están en `evidencias/temas`.

## ARQ / NUBE — Versión 2.0

Ampliación del proyecto: identidad editorial industrial, diagramas numerados, Laboratorio de decisiones y dossier independiente. Las cuatro funciones del Manual 08 se conservan.

- Matriz ponderada con inicialización neutral y sensibilidad al retirar criterios.
- Alcance por conexiones mediante búsqueda en anchura; no es simulación de disponibilidad.
- Plan de validación con prioridad didáctica y evidencia de aceptación.
- Dossier de cinco archivos que conserva los juicios y excluye el chat.
- 52 pruebas de código; verificación de navegador de CTA, carga, matriz, alcance, descarga y móvil.
- 308 comprobaciones de contraste locales entre seis pestañas y dos temas.
- Presentación de 15 diapositivas, PDF y guion por integrante en `docs/entrega/arq02`.
- Cuaderno de construcción actualizado: 43 celdas, módulos nuevos y fuentes con licencia OFL.

La identidad se documenta en GUIA_VISUAL_ARQ02.md y la metodología en VALOR_AGREGADO_ARQ02.md. El registro final de publicación se entrega con el paquete descargable; las pruebas locales no sustituyen la verificación del servicio en Render.

### Cierre verificado de la versión 2.0

El despliegue `dep-dc9cjjom7kps73fr5mp0` quedó **live** con el commit de código `47c3597e5844cc81a2657641b13fd2f6af863c1e`. [GitHub Actions](https://github.com/kewin-gacha/proyecto-programacion-en-la-nube/actions/runs/47351121618) aprobó las 52 pruebas, la construcción y el arranque del contenedor con UID 10001 y tres fuentes TTF disponibles.

El navegador completó el laboratorio y las descargas en la URL pública, además de 246 comprobaciones de contraste. Gemini respondió realmente a la conexión, generó una arquitectura estructurada y respondió en el chat. El primer recorrido concurrente de IA agotó la espera del navegador; la repetición secuencial se completó. No se presenta como una prueba de carga.

El primer intento de despliegue falló por permisos de la carpeta de fuentes; se corrigieron y se verificó el reemplazo saludable. Las evidencias finales están en `evidencias/arq02/publicado/VALIDACION_FINAL.json`. Los commits posteriores de documentos o presentación pueden omitir CI y Render con marcadores explícitos: no modifican el código desplegado.
