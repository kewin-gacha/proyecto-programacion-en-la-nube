"""Interfaz Gradio del proyecto. Ejecutar: python app.py."""
import html
import os
from pathlib import Path

os.environ.setdefault('GRADIO_ANALYTICS_ENABLED', 'False')
import gradio as gr
import arquitecto
import gemini_cliente as gc

AUTORES = os.getenv('AUTORES', 'María José Zea · Kewin Damian Gacha Guayacan · Juan Felipe Peña · Angelo Pedroza')
INICIO = '''## Del problema a una arquitectura que pueda explicar
Describa su proyecto, compare servicios entre nubes y revise qué falta antes de construir.
El diseño es una propuesta: las decisiones se contrastan con el catálogo y con su contexto.

| Espacio | Qué obtiene | Motor |
|---|---|---|
| **Diseñar** | Componentes, diagrama, decisiones, riesgos y primeros pasos | Gemini + reglas |
| **Plantillas** | Seis referencias: web, lotes, sensores, ML, RAG y esta aplicación | Catálogo local |
| **Revisar** | Ocho comprobaciones de presencia y registro de sus iteraciones | Reglas locales |
| **Preguntar** | Conversación sobre el diseño seleccionado, hasta diez preguntas | Gemini |

**Para empezar sin clave:** abra Plantillas, elija un caso y cambie de nube. Puede descargar
el expediente con el informe, diagrama, equivalencias, JSON y un cuaderno de revisión para Colab.

**Para una propuesta propia:** abra Diseñar, describa los datos, usuarios y tiempo de respuesta;
revise las decisiones y use Preguntar para discutir alternativas.
'''


def estado_cuota(verificada=False):
    conexion = 'Clave configurada; conexión pendiente de prueba' if gc.configurado() else 'Sin clave de API · Plantillas y Revisar disponibles'
    if verificada and gc.configurado():
        conexion = 'Conexión con Gemini verificada en esta sesión'
    return f'**{conexion}**\n\nPresupuesto local: **{gc.consultas_restantes()}/{gc.LIMITE_DIARIO}** intentos disponibles. Se reinicia a medianoche UTC y al reiniciar el proceso. No representa la cuota real de Google.'


def probar_conexion():
    try:
        respuesta = gc.preguntar('Responde en una sola frase: ¿qué hace un arquitecto de soluciones en la nube?')
        import reglas
        return 'Conexión verificada. Gemini respondió:\n' + reglas.ocultar_datos(respuesta.text)[0], estado_cuota(True), True
    except Exception as error:
        return gc.mensaje_seguro(error), estado_cuota(False), False


with gr.Blocks(title='Arquitecto en la nube · USTA', delete_cache=(3600, 3600)) as demo:
    gr.HTML('<header id="cabecera"><div class="eyebrow">USTA / Laboratorio de computación en la nube</div>'
            '<h1>Arquitecto en la nube</h1><p>Diseñe con criterio. Compare tres nubes.<br>'
            'Convierta una idea en un diagrama, decisiones y un plan de mejora.</p>'
            '<div class="firma">' + html.escape(AUTORES) + '</div></header>')
    diseno_actual = gr.State(None)
    conexion_verificada = gr.State(False)
    with gr.Tabs():
        with gr.Tab('Inicio'):
            gr.HTML('<div id="metricas"><div class="metrica"><strong>03</strong><span>Nubes para comparar</span></div>'
                    '<div class="metrica"><strong>06</strong><span>Arquitecturas de referencia</span></div>'
                    '<div class="metrica"><strong>08</strong><span>Comprobaciones de presencia</span></div></div>')
            with gr.Row():
                with gr.Column(scale=2):
                    gr.Markdown(INICIO)
                with gr.Column(scale=1):
                    with gr.Group():
                        gr.Markdown('### Conexión y presupuesto')
                        cuota = gr.Markdown(estado_cuota())
                        boton_prueba = gr.Button('Probar conexión con Gemini', variant='primary')
                        salida_prueba = gr.Textbox(label='Resultado de la prueba', lines=4, interactive=False)
                        boton_prueba.click(probar_conexion, outputs=[salida_prueba, cuota, conexion_verificada])
                    gr.Markdown('**El chat de Gemini y la API son accesos distintos.** Configure su clave en '
                                'los secretos del servidor, nunca en este formulario. El modelo y su cuota dependen de la cuenta.')
            with gr.Accordion('Alcance y fuentes para verificar la propuesta', open=False):
                gr.Markdown('''Gemini propone; el catálogo proporciona nombres y las reglas reconocen categorías.
La aplicación **no consulta la web, no despliega infraestructura y no comprueba configuraciones**.
Las equivalencias son funcionales: no garantizan prestaciones, precios o garantías idénticas.
Un 8/8 indica presencia de categorías; no certifica seguridad, respaldo ni tolerancia a fallos.

Verifique precios, regiones y límites antes de aprovisionar:
[Google Cloud](https://cloud.google.com/products/calculator) ·
[AWS](https://calculator.aws/) · [Azure](https://azure.microsoft.com/pricing/calculator/) ·
[API de Gemini](https://ai.google.dev/gemini-api/docs/rate-limits) ·
[Render Free](https://render.com/docs/free).''')
        with gr.Tab('Diseñar'):
            arquitecto.pestana_disenar(diseno_actual)
        with gr.Tab('Plantillas'):
            plantilla, nube, descripcion, salidas = arquitecto.pestana_plantillas(diseno_actual)
        with gr.Tab('Revisar'):
            arquitecto.pestana_revisar()
        with gr.Tab('Preguntar'):
            arquitecto.pestana_preguntar(diseno_actual)
    gr.HTML('<footer id="pie">Computación en la Nube · Facultad de Estadística · Universidad Santo Tomás<br>'
            'Proyecto académico · Equipo USTA · versión 1.3<br>'
            'No ingrese claves ni datos personales. El filtro automático es parcial; revise su texto antes de enviarlo a Gemini.</footer>')
    demo.load(estado_cuota, outputs=cuota)
    demo.load(arquitecto.ver_plantilla, inputs=[plantilla, nube], outputs=[descripcion, *salidas])
    diseno_actual.change(estado_cuota, inputs=conexion_verificada, outputs=cuota)

CSS = Path(__file__).with_name('estilo.css').read_text()
TEMA = gr.themes.Soft(primary_hue='teal', secondary_hue='slate', neutral_hue='slate', font=['Inter', 'system-ui', 'sans-serif']).set(
    body_text_color='#243746', body_text_color_dark='#e2e8f0',
    body_text_color_subdued='#526774', body_text_color_subdued_dark='#b7c6d6',
    block_label_text_color='#43566a', block_label_text_color_dark='#cbd5e1',
    block_title_text_color='#163442', block_title_text_color_dark='#f1f5f9',
    button_primary_background_fill='*primary_700',
    button_primary_background_fill_dark='*primary_700',
    button_primary_background_fill_hover='*primary_800',
    button_primary_background_fill_hover_dark='*primary_800',
    button_primary_border_color='*primary_700',
    button_primary_border_color_dark='*primary_700')

if __name__ == '__main__':
    demo.queue(max_size=16, default_concurrency_limit=1).launch(
        server_name='0.0.0.0', server_port=int(os.getenv('PORT', '7860')),
        theme=TEMA, css=CSS, show_error=False, max_file_size='2mb', footer_links=[])
