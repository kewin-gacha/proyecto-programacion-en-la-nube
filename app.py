"""Interfaz Gradio del proyecto. Ejecutar: python app.py."""
import html
import os
from pathlib import Path

os.environ.setdefault('GRADIO_ANALYTICS_ENABLED', 'False')
import gradio as gr
import arquitecto
import laboratorio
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


HERO = '<header id="cabecera" class="industrial-hero">' +     '<div class="hero-top"><span>USTA / COMPUTACIÓN EN LA NUBE</span><span>ARQ–02 / DOSSIER COMPUTACIONAL</span></div>' +     '<div class="hero-grid"><div class="hero-spine" aria-hidden="true"><b>02</b><span>INPUT<br>LOGIC<br>OUTPUT</span><i></i></div>' +     '<div class="hero-title"><span class="eyebrow">DISEÑO DE SISTEMAS / DATOS + IA</span><h1>ARQUITECTO<br>EN LA NUBE</h1>' +     '<p>Transforme una idea en una arquitectura.<br>Compare alternativas. Defienda sus decisiones.</p></div>' +     '<div class="hero-system"><span class="eyebrow">MANIFIESTO DEL SISTEMA</span>' +     '<svg class="system-map" viewBox="0 0 360 150" role="img" aria-label="Flujo: proyecto, Gemini, reglas y decisión">' +     '<defs><pattern id="reticula" width="18" height="18" patternUnits="userSpaceOnUse"><path d="M18 0H0V18" fill="none" stroke="#393832" stroke-width=".6"/></pattern></defs>' +     '<rect width="360" height="150" fill="url(#reticula)"/><path d="M12 12h20M12 12v20M348 12h-20M348 12v20M12 138h20M12 138v-20M348 138h-20M348 138v-20" stroke="#ff5b05" fill="none"/>' +     '<path d="M28 74H332" stroke="#ece9e1"/><g fill="#111" stroke="#ece9e1"><rect x="28" y="48" width="82" height="50"/><rect x="138" y="48" width="82" height="50"/></g>' +     '<rect x="248" y="48" width="82" height="50" fill="#ff5b05"/><g font-family="monospace" font-size="10" text-anchor="middle"><text x="69" y="78" fill="#ece9e1">GEMINI</text><text x="179" y="78" fill="#ece9e1">REGLAS</text><text x="289" y="78" fill="#111">DECISIÓN</text></g></svg>' +     '<p>La IA propone.<br>El código comprueba.<br><strong>El equipo decide.</strong></p><span class="micro">CATÁLOGO MULTINUBE / CRITERIO HUMANO</span></div></div>' +     '<div class="hero-authors">' + ''.join('<span><small>'+str(i).zfill(2)+'</small>'+html.escape(n.strip())+'</span>' for i,n in enumerate(AUTORES.split('·'),1)) + '</div></header>'

with gr.Blocks(title='ARQ / NUBE · Arquitecto en la nube', delete_cache=(3600, 3600)) as demo:
    gr.HTML(HERO)
    gr.HTML('<div class="workspace-label"><span>WORKSPACE / OPERACIONES</span><span>CONSTRUIR → REVISAR → DECIDIR</span></div>')
    diseno_actual = gr.State(None)
    conexion_verificada = gr.State(False)
    with gr.Tabs() as espacios:
        with gr.Tab('Inicio', id='inicio'):
            gr.HTML('<div id="metricas"><div class="metrica"><strong>03</strong><div><small>CATÁLOGO / A</small><span>Nubes para comparar</span></div></div>'
                    '<div class="metrica"><strong>06</strong><div><small>REFERENCIAS / B</small><span>Arquitecturas para explorar</span></div></div>'
                    '<div class="metrica"><strong>08</strong><div><small>REVISIÓN / C</small><span>Controles de presencia</span></div></div></div>')
            with gr.Row():
                with gr.Column(scale=2):
                    gr.HTML('<section class="section-lead"><span class="eyebrow">01 / PUNTO DE PARTIDA</span>'
                            '<h2>NO SOLO GENERAR.<br>PODER EXPLICAR.</h2>'
                            '<p>Una propuesta útil muestra sus decisiones, alternativas y límites. Este espacio convierte la descripción de su proyecto en un diseño que puede revisar y defender.</p></section>')
                    with gr.Row():
                        ir_diseno = gr.Button('Empezar mi diseño', variant='primary')
                        ir_lab = gr.Button('Explorar el laboratorio', variant='secondary')
                    gr.HTML('<div class="operation-list">'
                            '<div><b>01</b><span>PROPONER</span><p>Describa el proyecto; Gemini estructura los componentes y las decisiones.</p></div>'
                            '<div><b>02</b><span>CONTRASTAR</span><p>El catálogo traduce servicios y las reglas revisan ocho categorías.</p></div>'
                            '<div><b>03</b><span>DEFENDER</span><p>Pondere alternativas, explore conexiones y reúna evidencia de validación.</p></div></div>')
                with gr.Column(scale=1):
                    with gr.Group(elem_id='panel-conexion'):
                        gr.HTML('<div class="panel-heading"><span>CONTROL / API</span><b>CONEXIÓN Y PRESUPUESTO</b></div>')
                        cuota = gr.Markdown(estado_cuota())
                        boton_prueba = gr.Button('Probar conexión con Gemini', variant='primary')
                        salida_prueba = gr.Textbox(label='Resultado de la prueba',lines=5,interactive=False)
                        boton_prueba.click(probar_conexion,outputs=[salida_prueba,cuota,conexion_verificada])
                    gr.Markdown('**Sin clave también puede explorar:** Plantillas, Revisar y Laboratorio no usan IA. '
                                'El chat y el diseño personalizado requieren la API de Gemini.')
            with gr.Accordion('Alcance y fuentes para verificar la propuesta',open=False):
                gr.Markdown('''Gemini propone; el catálogo proporciona nombres y las reglas reconocen categorías.
La aplicación **no consulta cuentas de nube, no crea infraestructura y no comprueba configuraciones**.
La matriz usa juicios del equipo; el análisis de conexiones es conceptual. Un 8/8 no certifica seguridad ni disponibilidad.

Verifique precios, regiones y límites:
[Google Cloud](https://cloud.google.com/products/calculator) · [AWS](https://calculator.aws/) ·
[Azure](https://azure.microsoft.com/pricing/calculator/) · [Gemini](https://ai.google.dev/gemini-api/docs/rate-limits) ·
[Render Free](https://render.com/docs/free).''')
        with gr.Tab('Diseñar',id='disenar'):
            gr.HTML('<div class="section-tag">02 / SÍNTESIS DE ARQUITECTURA — GEMINI + REGLAS</div>')
            arquitecto.pestana_disenar(diseno_actual)
        with gr.Tab('Plantillas',id='plantillas'):
            gr.HTML('<div class="section-tag">03 / BIBLIOTECA DE REFERENCIAS — CATÁLOGO LOCAL</div>')
            plantilla,nube,descripcion,salidas=arquitecto.pestana_plantillas(diseno_actual)
        with gr.Tab('Revisar',id='revisar'):
            gr.HTML('<div class="section-tag">04 / CONTROL DE PRESENCIA — SIN IA</div>')
            arquitecto.pestana_revisar()
        with gr.Tab('Preguntar',id='preguntar'):
            gr.HTML('<div class="section-tag">05 / CONVERSACIÓN CON CONTEXTO — GEMINI</div>')
            arquitecto.pestana_preguntar(diseno_actual)
        with gr.Tab('Laboratorio',id='laboratorio'):
            laboratorio.pestana_laboratorio(diseno_actual)
    gr.HTML('<footer id="pie"><div class="footer-wordmark">ARQ / NUBE</div><div><b>EXPEDIENTE 02 / VERSIÓN 2.0</b><br>'
            'Computación en la Nube · Universidad Santo Tomás<br>No ingrese claves ni datos personales. El filtro automático es parcial.</div>'
            '<div class="footer-barcode" aria-hidden="true"></div></footer>')
    ir_diseno.click(lambda:gr.Tabs(selected='disenar'),outputs=espacios)
    ir_lab.click(lambda:gr.Tabs(selected='laboratorio'),outputs=espacios)
    demo.load(estado_cuota,outputs=cuota)
    demo.load(arquitecto.ver_plantilla,inputs=[plantilla,nube],outputs=[descripcion,*salidas])
    diseno_actual.change(estado_cuota,inputs=conexion_verificada,outputs=cuota)

CSS=Path(__file__).with_name('estilo.css').read_text()
TEMA=gr.themes.Base(primary_hue='orange',secondary_hue='gray',neutral_hue='gray',font=['Arial','sans-serif']).set(
    body_background_fill='#efede6',body_background_fill_dark='#121212',
    body_text_color='#20201d',body_text_color_dark='#eeece5',
    body_text_color_subdued='#55554e',body_text_color_subdued_dark='#bcb9ad',
    block_background_fill='#f7f5ee',block_background_fill_dark='#1c1c1b',
    block_border_color='#bcb9ae',block_border_color_dark='#575650',
    block_label_text_color='#33332d',block_label_text_color_dark='#eeece5',
    block_title_text_color='#20201d',block_title_text_color_dark='#eeece5',
    button_primary_background_fill='#ff5b05',button_primary_background_fill_dark='#ff5b05',
    button_primary_background_fill_hover='#ee4e00',button_primary_background_fill_hover_dark='#ee4e00',
    button_primary_text_color='#111111',button_primary_text_color_dark='#111111',
    button_primary_border_color='#111111',button_primary_border_color_dark='#ff5b05',
    input_background_fill='#ffffff',input_background_fill_dark='#262623',
    button_secondary_background_fill='#e2dfd5',button_secondary_background_fill_dark='#292925',
    button_secondary_text_color='#111111',button_secondary_text_color_dark='#eeece5',
    border_color_primary='#bcb9ae',border_color_primary_dark='#575650',
    link_text_color='#a33500',link_text_color_dark='#ff9864',
    block_radius='0px',button_large_radius='0px',button_small_radius='0px',input_radius='0px')

if __name__=='__main__':
    demo.queue(max_size=16,default_concurrency_limit=1).launch(
        server_name='0.0.0.0',server_port=int(os.getenv('PORT','7860')),
        theme=TEMA,css=CSS,show_error=False,max_file_size='2mb',footer_links=[])
