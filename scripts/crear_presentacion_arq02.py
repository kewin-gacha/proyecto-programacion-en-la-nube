"""Crear una presentación editable y un PDF con la identidad ARQ / NUBE.
Requiere python-pptx, reportlab, PyMuPDF y Pillow en el entorno de diseño.
"""
from pathlib import Path
import json
import math
import shutil
import textwrap

from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.graphics.barcode.qr import QrCodeWidget
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/entrega/arq02';OUT.mkdir(parents=True,exist_ok=True)
ASSETS=OUT/'recursos'
CAPTURAS=ROOT/'docs/evidencias/arq02'
W,H=960,540
PAPER='EFEDE6';INK='111111';ORANGE='FF5B05';MUTED='615D55';LINE='C7C1B5';WHITE='F4F1E9'
FONTS={'display':('Barlow Condensed','BarlowCondensed-Bold.ttf'),
       'sans':('Barlow','Barlow-Regular.ttf'),'mono':('IBM Plex Mono','IBMPlexMono-Regular.ttf')}
for key,(_,file) in FONTS.items():pdfmetrics.registerFont(TTFont(key,str(ROOT/'assets/fonts'/file)))
notes=json.loads((OUT/'notas_presentacion.json').read_text())
prs=Presentation();prs.slide_width=Pt(W);prs.slide_height=Pt(H)
prs.core_properties.title='ARQ / NUBE — Arquitecto en la nube'
prs.core_properties.author='Equipo USTA'
prs.core_properties.subject='Computación en la Nube — Dossier de decisiones'
pdf=canvas.Canvas(str(OUT/'Presentacion_ARQ_NUBE.pdf'),pagesize=(W,H))
pdf.setTitle('ARQ / NUBE — Arquitecto en la nube');pdf.setAuthor('Equipo USTA')
manifest=[];slide=None;num=0;bg=None


def rect(x,y,w,h,color,stroke=None,lw=.7):
    shape=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,Pt(x),Pt(y),Pt(w),Pt(h))
    shape.fill.solid();shape.fill.fore_color.rgb=RGBColor.from_string(color)
    if stroke:shape.line.color.rgb=RGBColor.from_string(stroke);shape.line.width=Pt(lw)
    else:shape.line.fill.background()
    pdf.setFillColor(HexColor('#'+color));pdf.setStrokeColor(HexColor('#'+(stroke or color)));pdf.setLineWidth(lw)
    pdf.rect(x,H-y-h,w,h,fill=1,stroke=bool(stroke))
    return shape


def line(x1,y1,x2,y2,color=INK,lw=.7):
    from pptx.enum.shapes import MSO_CONNECTOR
    shape=slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Pt(x1),Pt(y1),Pt(x2),Pt(y2));shape.line.color.rgb=RGBColor.from_string(color);shape.line.width=Pt(lw)
    pdf.setStrokeColor(HexColor('#'+color));pdf.setLineWidth(lw);pdf.line(x1,H-y1,x2,H-y2)


def text(x,y,w,h,value,size=20,font='sans',color=INK,leading=1.12,spacing=0,align='left'):
    lines=[]
    for paragraph in value.split('\n'):
        current=''
        for word in paragraph.split(' '):
            candidate=(current+' '+word).strip()
            if current and pdfmetrics.stringWidth(candidate,font,size)+max(len(candidate)-1,0)*spacing>w:
                lines.append(current);current=word
            else:current=candidate
        lines.append(current)
    while (len(lines)*size*leading>h or any(pdfmetrics.stringWidth(t,font,size)+max(len(t)-1,0)*spacing>w for t in lines)) and size>7:
        size-=.5
    tf=slide.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h)).text_frame
    tf.clear();tf.word_wrap=False;tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0;tf.vertical_anchor=MSO_ANCHOR.TOP
    from pptx.enum.text import PP_ALIGN
    for i,t in enumerate(lines):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.space_after=Pt(0);p.space_before=Pt(0);p.line_spacing=Pt(size*leading)
        p.alignment=PP_ALIGN.RIGHT if align=='right' else PP_ALIGN.LEFT
        run=p.add_run();run.text=t;run.font.name=FONTS[font][0];run.font.size=Pt(size);run.font.bold=font=='display';run.font.color.rgb=RGBColor.from_string(color)
        if spacing:run._r.get_or_add_rPr().set('spc',str(int(spacing*100)))
        obj=pdf.beginText();obj.setTextOrigin(x if align=='left' else x+w-pdfmetrics.stringWidth(t,font,size)-max(len(t)-1,0)*spacing,H-y-size*.84-i*size*leading)
        obj.setFont(font,size);obj.setFillColor(HexColor('#'+color));obj.setCharSpace(spacing);obj.textOut(t);pdf.drawText(obj)
    manifest.append({'slide':num,'text':value,'font':font,'size':size,'box':[x,y,w,h]})
    return tf


def image(path,x,y,w,h):
    im=Image.open(path);iw,ih=im.size;scale=min(w/iw,h/ih);nw,nh=iw*scale,ih*scale;xx=x+(w-nw)/2;yy=y+(h-nh)/2
    slide.shapes.add_picture(str(path),Pt(xx),Pt(yy),width=Pt(nw),height=Pt(nh))
    pdf.drawImage(str(path),xx,H-yy-nh,width=nw,height=nh,mask='auto')


def cross(x,y,size=12,color=ORANGE):
    line(x-size,y,x+size,y,color,.8);line(x,y-size,x,y+size,color,.8)


def bars(x,y,w,h,color=INK):
    widths=[2,1,4,1,2,3,1,2,5,1,3,1,2,1,4,2,1,3,1,2,4,1,2,1]
    unit=w/(sum(widths)+len(widths)*2);xx=x
    for width in widths:rect(xx,y,width*unit,h,color);xx+=(width+2)*unit


def new(background=PAPER,label='DOSSIER / ARQ NUBE'):
    global slide,num,bg
    num+=1;bg=background;slide=prs.slides.add_slide(prs.slide_layouts[6]);rect(0,0,W,H,bg)
    color=WHITE if bg==INK else INK
    text(36,25,820,20,label,9,'mono',ORANGE if bg==INK else color,spacing=.6)
    text(866,25,58,20,f'{num:02} / 15',9,'mono',color,align='right')
    line(36,501,924,501,LINE if bg==PAPER else ('33332F' if bg==INK else INK),.6)
    text(36,514,780,15,'USTA / COMPUTACIÓN EN LA NUBE / MARÍA JOSÉ · KEWIN · JUAN FELIPE · ANGELO',7.5,'mono',color)
    return slide


def title(value,color=None,size=58):
    text(36,66,888,100,value,size,'display',color or (WHITE if bg==INK else INK),leading=.95)


def finish():
    n=notes[num-1]
    slide.notes_slide.notes_text_frame.text=f"{n['autor']} / {n['tiempo']}\n\n{n['guion']}\n\nDEMOSTRACIÓN: {n['accion']}"
    pdf.showPage()


# 01 — portada
new(INK,'EXPEDIENTE 02 / DISEÑO DE SISTEMAS')
rect(0,0,180,H,ORANGE)
text(18,35,145,165,'02',176,'display',INK,leading=.85)
text(20,270,146,140,'ARQ /\nNUBE',65,'display',INK,leading=.9)
bars(24,446,132,42,INK)
text(220,85,700,215,'ARQUITECTO\nEN LA NUBE',103,'display',WHITE,leading=.86)
text(224,324,630,65,'Una propuesta se genera.\nUna arquitectura se defiende.',27,'sans',WHITE)
line(224,408,916,408,'5C5951')
for i,(n,d) in enumerate([('03','NUBES'),('06','REFERENCIAS'),('08','CONTROLES')]):
    text(224+i*226,425,80,60,n,54,'display',ORANGE)
    text(310+i*226,443,120,20,d,9,'mono',WHITE)
text(224,487,670,18,'MARÍA JOSÉ ZEA · KEWIN DAMIAN GACHA GUAYACAN · JUAN FELIPE PEÑA · ANGELO PEDROZA',8.2,'sans',WHITE)
cross(901,71,14);finish()

# 02 — problema
new(ORANGE,'01 / EL PROBLEMA')
text(36,83,665,300,'UN DIAGRAMA\nNO ES UNA\nDECISIÓN.',102,'display',INK,leading=.86)
text(40,400,610,56,'Elegir un servicio exige explicar la alternativa,\nel riesgo y la evidencia que todavía falta.',21,'sans',INK)
rect(738,76,186,399,PAPER)
for i,(k,t,d) in enumerate([('01','ELEGIR','¿Con qué criterio?'),('02','COMPROBAR','¿Qué valida el código?'),('03','DEFENDER','¿Qué evidencia falta?')]):
    yy=94+i*125;text(752,yy,154,24,k,11,'mono',MUTED);text(752,yy+29,160,44,t,35,'display');text(752,yy+78,152,36,d,13)
    if i<2:line(752,yy+113,910,yy+113,LINE)
finish()

# 03 — interfaz
new(PAPER,'02 / SISTEMA DE TRABAJO');title('UNA IDEA. TRES NUBES.',size=61)
text(36,181,230,175,'Una decisión\nque podemos\nexplicar.',43,'display',INK,leading=.96)
text(36,365,228,72,'IA + CATÁLOGO\n+ REGLAS\n+ CRITERIO HUMANO',12,'mono',MUTED)
rect(291,158,633,321,INK)
ui=CAPTURAS/'01-inicio.png'
im=Image.open(ui);crop=ASSETS/'interfaz-portada.png';im.crop((70,20,1370,min(im.height,750))).save(crop)
image(crop,297,164,621,309);cross(914,170,8);finish()

# 04 — componentes
new(INK,'03 / ARQUITECTURA DE LA APLICACIÓN');title('LA IA PROPONE. EL CÓDIGO COMPRUEBA.',size=53)
def node(x,y,w,h,t,sub,accent=False):
    rect(x,y,w,h,ORANGE if accent else '1B1B19',None if accent else '77736A')
    text(x+13,y+15,w-26,38,t,28,'display',INK if accent else WHITE)
    text(x+13,y+60,w-26,h-65,sub,9,'mono',INK if accent else 'C9C5BA')
node(36,246,160,110,'NAVEGADOR','PROYECTO / PREGUNTA')
node(245,246,168,110,'GRADIO','ESTADO POR SESIÓN')
node(466,157,202,110,'GEMINI','JSON / CONVERSACIÓN',True)
node(466,330,202,110,'CATÁLOGO + REGLAS','VALIDACIÓN / EQUIVALENCIAS')
node(719,246,205,110,'DOSSIER','DIAGRAMA / DECISIONES',True)
for x1,y1,x2,y2 in [(196,301,245,301),(413,280,466,213),(413,322,466,384),(668,213,719,280),(668,384,719,323)]:line(x1,y1,x2,y2,'CECAC0',1.2)
text(37,445,380,30,'LABORATORIO: CÓDIGO LOCAL / SIN IA',10,'mono',ORANGE);finish()

# 05 — contrato
new(PAPER,'04 / RESPUESTA ESTRUCTURADA');title('UN CONTRATO ANTES DEL DIBUJO.')
rect(36,166,423,300,ORANGE)
text(56,188,380,70,'{ ESTRUCTURA }',53,'display')
text(56,280,368,145,'01 / Tipos y límites de respuesta.\n02 / Categorías normalizadas.\n03 / Conexiones con extremos válidos.\n04 / Respaldo identificado si falla la IA.',17,'sans',INK,leading=1.5)
rect(486,166,438,300,INK)
text(505,185,400,25,'ESQUEMA RESUMIDO / PYDANTIC',10,'mono',ORANGE)
text(505,237,395,180,'titulo: str\ncomponentes: list[Componente]\nconexiones: list[Conexion]\ndecisiones: list[Decision]\nriesgos: list[str]\npasos: list[str]',16,'mono',WHITE,leading=1.45)
finish()

# 06 — vista simplificada nativa del caso real conservado / datos ficticios
new(INK,'05 / CASO FICTICIO — RESPUESTA REAL CONSERVADA');title('VENTAS / UN LOTE CADA NOCHE.')
text(36,190,175,90,'15',92,'display',ORANGE);text(39,284,164,35,'PUNTOS DE ATENCIÓN',10,'mono',WHITE)
text(36,334,175,90,'20',92,'display',ORANGE);text(39,429,164,35,'ANALISTAS / DÍA SIGUIENTE',10,'mono',WHITE)
for xx,etiqueta,servicio,accent in [(244,'OBJETOS','Cloud Storage',False),(478,'FUNCIÓN','Cloud Run functions',True),(712,'DATOS SQL','Cloud SQL',False)]:
    rect(xx,190,212,112,ORANGE if accent else PAPER)
    text(xx+14,206,184,48,etiqueta,34,'display',INK)
    text(xx+14,264,184,28,servicio,15,'sans',INK)
text(458,231,20,28,'→',20,'mono',ORANGE);text(691,231,20,28,'→',20,'mono',ORANGE)
for xx,t,servicio in [(329,'SECRETOS','Secret Manager'),(624,'OBSERVABILIDAD','Cloud Monitoring')]:
    rect(xx,353,260,90,'1B1B19','77736A')
    text(xx+14,364,232,35,t,28,'display',WHITE);text(xx+14,407,232,25,servicio,16,'sans',WHITE)
line(459,353,559,302,'CECAC0',1.2);line(607,302,753,353,'CECAC0',1.2)
text(245,460,677,24,'VISTA SIMPLIFICADA / PLANO COMPLETO Y FLUJOS EN EL DOSSIER',9,'mono','C9C5BA')
finish()

# 07 — valor
new(PAPER,'06 / VALOR AÑADIDO');title('DEL RESULTADO AL RAZONAMIENTO.')
for i,(n,t,body) in enumerate([('01','PONDERAR','Hacer explícitos los juicios\ny observar qué criterio\nsostiene la preferencia.'),('02','RASTREAR','Seguir conexiones del grafo\nsin confundir una ruta\ncon una falla comprobada.'),('03','VALIDAR','Transformar una brecha\nen una acción y una\nevidencia de aceptación.')]):
    xx=36+i*302;rect(xx,164,284,310,INK if i==1 else ('E3DFD3' if i==2 else ORANGE))
    cc=WHITE if i==1 else INK;text(xx+18,179,245,108,n,107,'display',ORANGE if i==1 else INK)
    text(xx+18,300,245,56,t,42,'display',cc)
    text(xx+18,369,245,90,body,17,'sans',cc)
finish()

# 08 — matriz
new(PAPER,'07 / LABORATORIO — DECIDIR');title('ELEGIR CON PESOS, NO POR INERCIA.')
image(ASSETS/'matriz-neutra.png',36,177,532,274)
rect(602,169,322,302,INK)
text(623,191,280,30,'PUNTUACIÓN PONDERADA',10,'mono',ORANGE)
text(623,245,280,98,'Σ (peso × juicio)\n────────────────\nΣ pesos',18,'mono',WHITE,leading=1.4)
text(623,375,280,75,'Inicio neutral: empate.\nRetirar un criterio permite\nexaminar la sensibilidad.',17,'sans',WHITE)
text(45,462,510,20,'JUICIOS DEL EQUIPO / NO SON BENCHMARKS NI PRECIOS',9,'mono',MUTED);finish()

# 09 — subgrafo editable: nodo examinado y sus destinos alcanzables
new(INK,'08 / LABORATORIO — EXAMINAR');title('ALCANCE, NO CERTEZA.')
rect(36,251,221,112,ORANGE);text(52,270,190,44,'API',45,'display',INK);text(52,326,190,23,'Cloud Run',16,'sans',INK)
for yy,t,serv in [(177,'BASE DE DATOS','Cloud SQL'),(358,'SECRETOS','Secret Manager')]:
    rect(360,yy,310,111,PAPER)
    text(378,yy+18,274,44,t,34,'display');text(378,yy+71,274,28,serv,17)
line(257,288,360,233,'CECAC0',1.5);line(257,330,360,414,'CECAC0',1.5)
text(317,242,28,26,'→',20,'mono',ORANGE);text(317,391,28,26,'→',20,'mono',ORANGE)
rect(713,169,211,304,ORANGE);text(731,178,175,120,'02',127,'display',INK)
text(731,313,175,62,'COMPONENTES\nALCANZABLES',27,'display',INK,leading=.96)
text(731,392,175,64,'Seguir las flechas\nno demuestra una\nfalla real.',16,'sans',INK)
text(40,468,640,20,'SUBGRAFO DE LA REFERENCIA WEB / NO REPRESENTA REDUNDANCIA',8.5,'mono','C9C5BA')
finish()

# 10 — validación
new(ORANGE,'09 / LABORATORIO — VALIDAR')
text(36,92,417,210,'8/8',205,'display',INK,leading=.85)
text(40,325,420,116,'PRESENCIA.\nNO CERTIFICACIÓN.',53,'display',INK,leading=.92)
for i,(t,b) in enumerate([('IAM','Probar acceso denegado\ncon una identidad no autorizada.'),('DATOS','Restaurar una copia\ny medir la recuperación.'),('OPERACIÓN','Provocar un error controlado\ny observar una alerta útil.')]):
    yy=92+i*128;rect(510,yy,414,113,PAPER);text(526,yy+12,160,37,t,33,'display');text(526,yy+54,374,48,b,17)
text(40,461,860,20,'EJEMPLOS DE CRITERIOS DE ACEPTACIÓN / NO SON PRUEBAS EJECUTADAS',9,'mono',INK);finish()

# 11 — expediente
new(INK,'10 / PORTABILIDAD DE LA DECISIÓN')
text(36,94,493,240,'UNA DECISIÓN\nQUE PUEDE\nREVISARSE.',81,'display',WHITE,leading=.9)
text(40,369,450,80,'Pesos, supuestos, rutas y evidencias\nquedan en un expediente descargable.\nLa conversación privada no se exporta.',20,'sans',WHITE)
rect(582,80,342,395,PAPER);rect(582,80,342,58,ORANGE)
text(599,96,308,30,'DOSSIER / 05 ARCHIVOS',23,'display')
for i,(code,name) in enumerate([('MD','Informe de decisiones'),('JSON','Juicios y resultados'),('CSV','Plan de validación'),('CSV','Alcance por conexiones'),('PNG','Diagrama de arquitectura')]):
    yy=160+i*43;text(600,yy,60,24,code,11,'mono',MUTED);text(667,yy,240,28,name,16)
    line(600,yy+32,905,yy+32,LINE,.5)
bars(604,407,296,43,INK);finish()

# 12 — despliegue, sin afirmar un gate de CI inexistente
new(PAPER,'11 / OPERACIÓN — GITHUB + DOCKER + RENDER');title('DEL COMMIT A UNA URL PÚBLICA.')
rect(36,239,202,110,INK);text(53,255,168,45,'GITHUB',36,'display',WHITE);text(53,310,168,22,'RAMA / main',11,'mono',ORANGE)
rect(348,159,228,104,INK);text(367,175,194,40,'ACTIONS',34,'display',WHITE);text(367,225,194,25,'PRUEBAS + BUILD',10,'mono',ORANGE)
rect(348,340,228,104,INK);text(367,356,194,40,'DOCKER / RENDER',31,'display',WHITE);text(367,405,194,24,'AUTO-DEPLOY',10,'mono',ORANGE)
rect(689,340,235,104,ORANGE);text(708,355,198,40,'APLICACIÓN',34,'display');text(708,405,198,24,'FREE / URL PÚBLICA',10,'mono')
line(238,269,348,210,INK,1.2);line(238,319,348,392,INK,1.2);line(576,392,689,392,INK,1.2)
text(36,379,236,81,'CI y despliegue se disparan\npor commit. Este servicio\nno espera el resultado de CI.',13,'sans',MUTED)
text(349,284,544,25,'CLAVE EN ENTORNO / USUARIO SIN PRIVILEGIOS / COLAB INDEPENDIENTE',8.5,'mono',MUTED);finish()

# 13 — demo
new(INK,'12 / DEMOSTRACIÓN REPRODUCIBLE');title('UN RECORRIDO SIN CONSUMIR IA.')
for i,(t,b) in enumerate([('CARGAR','Referencia Web o API con contenedores.'),('PONDERAR','Calcular la matriz neutral: empate.'),('EXAMINAR','Seleccionar API: dos nodos alcanzables.'),('CONSERVAR','Abrir el plan y descargar el dossier.')]):
    yy=175+i*72;line(36,yy-8,924,yy-8,'5C5951');text(40,yy,54,44,f'{i+1:02}',34,'display',ORANGE)
    text(116,yy,223,44,t,33,'display',WHITE);text(366,yy+8,542,36,b,19,'sans',WHITE)
finish()

# 14 — límites y pendientes
new(PAPER,'13 / ALCANCE Y ENTREGA')
text(36,83,495,254,'CONSTRUIDO.\nPROBADO.\nPOR DEFENDER.',79,'display',INK,leading=.91)
text(40,370,460,82,'52 pruebas de código, análisis determinista\ny una identidad visual coherente.\nNo equivalen a una auditoría de la nube.',20)
for i,(t,b) in enumerate([('ENTREGADO','App, dossier, presentación,\nguion y evidencias.'),('POR COMPLETAR','Colab propio, captura Free,\nvideo y entrega en Moodle.'),('LÍMITES','Juicios subjetivos, rutas conceptuales\ny datos del caso ficticios.')]):
    yy=89+i*124;line(577,yy-7,924,yy-7,LINE);text(580,yy,340,39,t,30,'display');text(580,yy+47,338,61,b,16)
text(40,470,884,18,'BASE: MANUAL 08 / I. D. LADINO VEGA · REFERENCIA VISUAL: SL/24, BEHANCE · FUENTES: OFL',7.8,'mono',MUTED)
finish()

# 15 — cierre / QR real
qr=QrCodeWidget('https://arquitecto-nube.onrender.com/');qr.qr.make();modules=qr.qr.modules
n=len(modules);scale=10;margin=4;im=Image.new('RGB',((n+2*margin)*scale,)*2,'white');draw=ImageDraw.Draw(im)
for row in range(n):
 for col in range(n):
    if modules[row][col]:draw.rectangle(((col+margin)*scale,(row+margin)*scale,(col+margin+1)*scale-1,(row+margin+1)*scale-1),fill='black')
qrpath=OUT/'qr-aplicacion.png';im.save(qrpath)
new(ORANGE,'14 / EL CRITERIO ES DEL EQUIPO')
text(36,104,660,240,'EL CRITERIO\nES DEL EQUIPO.',100,'display',INK,leading=.9)
text(40,389,600,67,'Proponer. Comparar. Cuestionar.\n¿Qué evidencia demuestra la decisión?',25,'sans',INK)
rect(723,130,201,258,PAPER);image(qrpath,733,140,181,181);text(737,338,174,37,'ABRIR APLICACIÓN',13,'mono',INK)
text(723,409,201,46,'arquitecto-nube.\nonrender.com',12,'mono',INK)
finish()

prs.save(OUT/'Presentacion_ARQ_NUBE.pptx');pdf.save()
# Verificar que los objetos nativos siguen dentro del lienzo.
loaded=Presentation(OUT/'Presentacion_ARQ_NUBE.pptx')
assert len(loaded.slides)==15
for s in loaded.slides:
    for shape in s.shapes:
        assert shape.left>=0 and shape.top>=0
        assert shape.left+shape.width<=loaded.slide_width+20 and shape.top+shape.height<=loaded.slide_height+20
(OUT/'manifiesto_diseno.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
import fitz
source=fitz.open(OUT/'Presentacion_ARQ_NUBE.pdf');assert len(source)==15
thumbs=[]
for i,page in enumerate(source):
    pix=page.get_pixmap(matrix=fitz.Matrix(1.2,1.2));p=OUT/f'diapositiva-{i+1:02}.png';pix.save(p)
    im=Image.open(p).convert('RGB');im.thumbnail((384,216));thumbs.append(im.copy())
contact=Image.new('RGB',(3*404,5*246),'#c7c1b5')
for i,im in enumerate(thumbs):contact.paste(im,(10+(i%3)*404,10+(i//3)*246))
contact.save(OUT/'vista-general.png')
print('Presentación editable, PDF y 15 vistas previas generados:',OUT)
