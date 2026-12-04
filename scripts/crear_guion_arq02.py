"""Construir un guion por integrante y notas de exposición coherentes con la PPT."""
import json
from pathlib import Path
from docx import Document
from docx.shared import Inches,Pt,RGBColor

root=Path(__file__).resolve().parents[1];out=root/'docs/entrega/arq02'
notas=json.loads((out/'notas_presentacion.json').read_text())
md=['# ARQ / NUBE — Guion de exposición','',
    'Duración propuesta: 12–15 minutos más preguntas. El docente no fijó una duración obligatoria en los materiales revisados.',
    '', '## Reparto','',
    '| Integrante | Diapositivas | Enfoque |','|---|---|---|',
    '| María José Zea | 01–03 | Problema, propósito y experiencia de uso |',
    '| Kewin Damian Gacha Guayacan | 04–06 | Integración, contrato y caso |',
    '| Juan Felipe Peña | 07–10 | Matriz, alcance y plan de validación |',
    '| Angelo Pedroza | 11–15 | Dossier, operación, demo y cierre |','',
    'Los textos son una base para ensayar. Mantengan las afirmaciones técnicas y exprésenlas con sus palabras; no es necesario leer literalmente.', '']
d=Document();sec=d.sections[0];sec.top_margin=sec.bottom_margin=Inches(.7)
d.styles['Normal'].font.name='Calibri';d.styles['Normal'].font.size=Pt(11)
for n in ['Title','Heading 1','Heading 2']:d.styles[n].font.color.rgb=RGBColor.from_string('111111')
d.add_paragraph('ARQ / NUBE — EXPEDIENTE 02','Subtitle');d.add_heading('GUION DE EXPOSICIÓN',0)
d.add_paragraph('12–15 minutos propuestos · Universidad Santo Tomás · Cuatro integrantes')
d.add_paragraph('La presentación PPTX incluye estas intervenciones en sus notas del presentador. El PDF conserva la estética para proyectar. Ensayen el recorrido y eviten mostrar secretos.')
for i,n in enumerate(notas,1):
    md.extend([f"## {i:02} / {n['titulo']}",'',f"**{n['autor']} · {n['tiempo']}**",'',n['guion'],'',f"**En pantalla:** {n['accion']}",''])
    d.add_heading(f"{i:02} / {n['titulo']}",1)
    d.add_paragraph(f"{n['autor']} · {n['tiempo']}",'Subtitle')
    d.add_paragraph(n['guion']);p=d.add_paragraph();p.add_run('En pantalla: ').bold=True;p.add_run(n['accion'])
qa=[
 ('¿Qué hace la IA y qué no?', 'Gemini propone la estructura y responde al chat. El catálogo, las reglas, los diagramas y el Laboratorio trabajan localmente. La app no consulta ni configura cuentas de nube.'),
 ('¿Por qué no recomendar una nube automáticamente?', 'La matriz recoge juicios del equipo y empieza en empate. Una preferencia solo tiene sentido con pesos y valoraciones justificados; no representa un benchmark.'),
 ('¿Qué significa retirar un criterio?', 'Se recalcula la media ponderada sin esa fila. Sirve para detectar dependencia de un juicio; no produce una probabilidad de éxito.'),
 ('¿La interrupción simulada prueba una falla?', 'No. Se sigue un grafo dirigido. Una conexión puede ser una consulta o un despliegue, y no demuestra dependencia de ejecución, ausencia de redundancia ni impacto físico.'),
 ('¿Un 8/8 significa que es seguro?', 'No. Es presencia de categorías. La configuración requiere pruebas: acceso denegado, restauración, alertas y trazabilidad.'),
 ('¿El ejemplo usa ventas reales?', 'No. Es un escenario ficticio. La respuesta real de Gemini se conservó como propuesta para discutir; no se implementó esa infraestructura de ventas.'),
 ('¿Por qué puede seguir funcionando sin Colab?', 'Render ejecuta el contenedor desde el código de GitHub. Colab es un entorno de construcción y prueba, no el proceso que sirve la URL pública.'),
 ('¿Qué falta para producción?', 'Autenticación, control distribuido de cuota, persistencia con retención y pruebas de configuración y recuperación, según el contexto. El contador actual es por proceso y se reinicia al reciclarlo.'),
 ('¿Qué aportó el equipo?', 'La identidad y diagramas, el Laboratorio ponderado con sensibilidad, el alcance del grafo, el plan con evidencias, el dossier, la validación y la documentación. Se reconoce expresamente la base docente.')]
md.extend(['## Preguntas para ensayar',''])
d.add_heading('Preguntas para ensayar',1)
for q,a in qa:
    md.extend([f'**{q}**',a,'']);d.add_heading(q,2);d.add_paragraph(a)
md.extend(['## Preparación de la demo','',
    '1. Abrir la URL antes de grabar: Render Free puede arrancar con demora tras inactividad.',
    '2. Para un recorrido estable, cargar la referencia Web o API con contenedores en Laboratorio.',
    '3. Calcular la matriz neutral, examinar API en contenedor, revisar el plan y descargar el dossier.',
    '4. Si cambian puntuaciones, identificar los valores como juicios hipotéticos y no como mediciones.',
    '5. Preparar las capturas y el PDF como respaldo. El dossier y la matriz no requieren API.',
    '6. Mantener cerrados Environment, AI Studio, notificaciones y archivos personales.',
    '7. Grabar a los cuatro, revisar el audio y entregar los enlaces según Moodle.', '',
    '## Pendientes académicos','',
    'Ejecutar y guardar la copia propia en Colab, confirmar el caso definitivo, tomar la captura Free sin secretos, grabar/publicar el video y entregar en Moodle. Estas acciones no se sustituyen por el guion ni por las pruebas automatizadas.'])
d.add_heading('Preparación y pendientes',1)
for x in ['Abrir la app antes de grabar para permitir el arranque de Free.','Usar el recorrido determinista si la API o la conexión fallan.','Cerrar paneles de secretos y notificaciones.','Ejecutar la copia propia en Colab; confirmar caso, captura Free, video y entrega en Moodle.']:
    d.add_paragraph(x,style='List Bullet')
d.save(out/'Guion_ARQ_NUBE.docx');(out/'Guion_ARQ_NUBE.md').write_text('\n'.join(md)+'\n')
assert len(Document(out/'Guion_ARQ_NUBE.docx').paragraphs)>50
print('Guion DOCX/Markdown y notas de 15 diapositivas listos.')

# Fichas individuales para repartir la exposición sin buscar dentro del guion completo.
import unicodedata
fichas=out/'guiones_individuales';fichas.mkdir(exist_ok=True)
for autor in dict.fromkeys(n['autor'] for n in notas):
    nombre=unicodedata.normalize('NFKD',autor).encode('ascii','ignore').decode().replace(' ','_')
    partes=[(i,n) for i,n in enumerate(notas,1) if n['autor']==autor]
    lineas=[f'# {autor} — ARQ / NUBE','',
            'Diapositivas: '+', '.join(str(i).zfill(2) for i,n in partes)+'.','',
            'Ensaye con sus palabras. Mantenga las distinciones entre propuesta, cálculo y evidencia.','']
    doc=Document();doc.styles['Normal'].font.name='Calibri';doc.styles['Normal'].font.size=Pt(11)
    doc.add_heading('ARQ / NUBE',0);doc.add_paragraph(autor,'Subtitle')
    for i,n in partes:
        lineas.extend([f"## {i:02} / {n['titulo']} · {n['tiempo']}",'',n['guion'],'',f"En pantalla: {n['accion']}",''])
        doc.add_heading(f"{i:02} / {n['titulo']}",1);doc.add_paragraph(n['tiempo']);doc.add_paragraph(n['guion']);doc.add_paragraph('En pantalla: '+n['accion'])
    (fichas/(nombre+'.md')).write_text('\n'.join(lineas)+'\n');doc.save(fichas/(nombre+'.docx'))
print('Cuatro fichas individuales generadas en DOCX y Markdown.')
