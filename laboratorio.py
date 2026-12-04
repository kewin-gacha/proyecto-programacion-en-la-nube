"""Interfaz del laboratorio de decisiones. Ninguna operación llama a Gemini."""
import html
import gradio as gr
import pandas as pd

import decisiones as d
import dibujo
import reglas
from catalogo import PLANTILLAS


def _seguro(funcion, *args):
    try:
        return funcion(*args)
    except ValueError as error:
        raise gr.Error(str(error)) from None


def pestana_laboratorio(activo):
    gr.HTML('<div class="section-lead"><span class="eyebrow">06 / LABORATORIO DE DECISIONES</span>'
            '<h2>EL DISEÑO SE<br>DEFIENDE CON CRITERIO.</h2>'
            '<p>Compare sus alternativas, examine conexiones y convierta las brechas en pruebas concretas. Sin consumir IA.</p></div>')
    cargado = gr.State(None)
    with gr.Row():
        fuente = gr.Dropdown(['Diseño activo']+list(PLANTILLAS),value=list(PLANTILLAS)[0],label='Arquitectura que desea estudiar',scale=3)
        cargar = gr.Button('Cargar análisis',variant='primary',scale=1)
    resumen = gr.HTML('<div class="empty-state">ELIJA UNA FUENTE / Pulse Cargar análisis para abrir su dossier.</div>')
    with gr.Tabs():
        with gr.Tab('01 / Decidir'):
            gr.Markdown('### Matriz de decisión multinube\nEdite **pesos de 0 a 5** y **puntuaciones de 1 a 5**. '
                        'Los valores iniciales son neutrales: no hay una nube ganadora predeterminada. '
                        'Las puntuaciones representan juicios del equipo, no mediciones de los proveedores.')
            matriz = gr.Dataframe(value=[r[:] for r in d.MATRIZ_INICIAL],
                headers=['Criterio','Peso','Google Cloud','AWS','Azure'],datatype=['str','number','number','number','number'],
                row_count=(5,'fixed'),column_count=(5,'fixed'),type='array',interactive=True,label='Pesos y puntuaciones del equipo')
            evaluar = gr.Button('Calcular decisión',variant='primary')
            with gr.Row():
                decision = gr.Markdown()
                comparacion = gr.Image(label='Puntuación ponderada del equipo',type='filepath')
            justificacion = gr.Textbox(label='Justificación y supuestos del equipo',lines=3,
                placeholder='Explique de dónde salen los puntajes, qué evidencia falta y qué podría cambiar la decisión.')
        with gr.Tab('02 / Examinar'):
            gr.Markdown('### Alcance por conexiones\nSeleccione un componente y siga sus flechas aguas abajo. '
                        '**Es una exploración del grafo**, no una simulación de disponibilidad o un pronóstico de falla. '
                        'No evalúa redundancia, failover ni configuración real.')
            componente = gr.Dropdown([],label='Componente de la arquitectura cargada',interactive=True)
            examinar = gr.Button('Examinar interrupción',variant='primary')
            alcance = gr.Markdown('Cargue una arquitectura para examinar sus conexiones.')
            imagen = gr.Image(label='Mapa de conexiones examinadas',type='filepath')
        with gr.Tab('03 / Validar'):
            gr.Markdown('### Ruta de mejoras con criterios de aceptación\nLas prioridades P0–P2 son una guía didáctica. '
                        'Una categoría presente debe validarse con evidencia; una categoría ausente debe discutirse antes de agregar infraestructura.')
            plan = gr.Dataframe(headers=['Prioridad','Pilar','Control','Presencia','Acción','Evidencia de aceptación'],
                                interactive=False,wrap=True,label='Backlog de validación')
    with gr.Row():
        exportar = gr.Button('Descargar dossier de decisiones',variant='primary')
        archivo = gr.File(label='Informe, matriz, alcance, plan y diagrama',interactive=False,height=90)
    gr.Markdown('**Alcance:** ninguna de estas herramientas accede a su cuenta de nube, mide latencia o crea recursos. '
                'El dossier contiene sus juicios y el análisis conceptual del diseño cargado.')

    def cargar_fuente(nombre, estado):
        diseno = _seguro(d.resolver_fuente,nombre,estado)
        revision = reglas.revisar_practicas([c['categoria'] for c in diseno['componentes']])
        pendientes = sum(not r['cumple'] for r in revision)
        cabecera = ('<div class="lab-summary"><div><span class="eyebrow">DOSSIER CARGADO / '+html.escape(diseno.get('origen','plantilla')).upper()+'</span>'
                    '<h3>'+html.escape(diseno['titulo'])+'</h3></div>'
                    f'<dl><div><dt>COMPONENTES</dt><dd>{len(diseno["componentes"]):02}</dd></div>'
                    f'<div><dt>CONEXIONES</dt><dd>{len(diseno["flechas"]):02}</dd></div>'
                    f'<div><dt>CATEGORÍAS AUSENTES</dt><dd>{pendientes:02}</dd></div></dl></div>')
        filas = [[r['prioridad'],r['pilar'],r['control'],r['presencia'],r['accion'],r['evidencia']] for r in d.plan_mejoras(diseno)]
        nombres = [c['nombre'] for c in diseno['componentes']]
        return diseno,cabecera,gr.Dropdown(choices=nombres,value=nombres[0]),filas

    def calcular(tabla):
        resultado = _seguro(d.evaluar_matriz,tabla)
        return d.resumen_matriz(resultado),dibujo.matriz_decision(resultado['scores'])

    def inspeccionar(diseno, nombre):
        if not diseno:
            raise gr.Error('Cargue una arquitectura antes de examinarla.')
        filas = _seguro(d.alcance_grafo,diseno,nombre)
        texto = (f'### {len(filas)} componentes alcanzables desde {nombre}\n'
                 'Siguiendo únicamente la dirección de las conexiones del diagrama. '
                 'Las rutas deben interpretarse con el significado de cada conexión.\n\n')
        texto += reglas.a_markdown(pd.DataFrame(filas,columns=['componente','saltos','relacion'])) if filas else 'No hay otros componentes aguas abajo.'
        imagen = dibujo.diagrama_arquitectura(diseno['titulo'],diseno['componentes'],diseno['flechas'],resaltados={nombre}|{f['componente'] for f in filas})
        return texto,imagen

    cargar.click(cargar_fuente,inputs=[fuente,activo],outputs=[cargado,resumen,componente,plan])
    evaluar.click(calcular,inputs=matriz,outputs=[decision,comparacion])
    examinar.click(inspeccionar,inputs=[cargado,componente],outputs=[alcance,imagen])
    exportar.click(lambda s,t,c,n:_seguro(d.exportar_expediente,s,t,c,n),
                   inputs=[cargado,matriz,componente,justificacion],outputs=archivo)
