"""Regenerar el laboratorio autocontenido a partir de los archivos actuales."""
import json
import base64, io, zipfile
from pathlib import Path

raiz=Path(__file__).resolve().parents[1]
celdas=[]
def agregar(tipo,texto):
    c={'cell_type':tipo,'metadata':{},'source':texto.splitlines(True),'id':f'equipo-{len(celdas):02}'}
    if tipo=='code': c.update(execution_count=None,outputs=[])
    celdas.append(c)

agregar('markdown', '''# Arquitecto en la nube · Laboratorio del equipo
**María José Zea · Kewin Damian Gacha Guayacan · Juan Felipe Peña · Angelo Pedroza**  
Computación en la Nube · Universidad Santo Tomás.

Adaptación del laboratorio y Manual 08 del docente Iván Darío Ladino Vega.
Conserva sus módulos y añade interfaz, exportaciones, validación y revisión por iteraciones.

**Guarde una copia en Drive. Ejecute celda por celda, en orden. No use Ejecutar todo.**
Las celdas no traen claves ni respuestas simuladas de Gemini.

## Parte 1 · cuentas (pasos 1–6)
1. Cree la clave de API en AI Studio, sin activar facturación.
2. Guárdela en el panel de secretos de Colab como `GEMINI_API_KEY` y habilite acceso.
3. Si la cuenta no tiene disponible el modelo del material, configure el secreto opcional `GEMINI_MODELO` con un identificador de modelo gratuito verificado en AI Studio.
4. Prepare un repositorio `arquitecto-nube` en GitHub y una cuenta de Render. No publique secretos.

La suscripción al chat de Gemini no sustituye el acceso a la API.''')
agregar('code', '''# Paso 3 · probar clave y modelo. No se imprime el valor de la clave.
import os
from google.colab import userdata
from google import genai
os.environ['GEMINI_API_KEY'] = userdata.get('GEMINI_API_KEY')
try:
    os.environ['GEMINI_MODELO'] = userdata.get('GEMINI_MODELO')
except userdata.SecretNotFoundError:
    os.environ['GEMINI_MODELO'] = 'gemini-3.5-flash-lite'
try:
    cliente = genai.Client(api_key=os.environ['GEMINI_API_KEY'])
    respuesta = cliente.models.generate_content(model=os.environ['GEMINI_MODELO'],
        contents='En una frase, ¿qué hace un arquitecto de soluciones en la nube?')
    print('Conexión verificada:', respuesta.text)
except Exception:
    print('No se completó la prueba. Revise acceso al modelo, permisos y cuota gratuita en AI Studio. No active facturación.')
    raise RuntimeError('Deténgase y revise la configuración antes de continuar.') from None
''')
agregar('markdown', '''## Parte 2 · preparar y construir (pasos 7–17)
El material indica no actualizar `google-genai` en Colab porque ya está instalado.
Se instalan las otras dependencias fijadas en el laboratorio. Si Colab solicita reiniciar la sesión,
hágalo y vuelva a ejecutar la prueba de clave antes de continuar. La app se escribe en `/content/arquitecto-nube`.

Las celdas `%%writefile` crean archivos; no arrancan el servidor. Compare cada salida con `Writing` u `Overwriting`.''')
agregar('code', '''%pip install -q gradio==6.32.0 pydantic==2.14.4 matplotlib==3.11.2 pandas==3.1.1
from pathlib import Path
carpeta = Path('/content/arquitecto-nube')
carpeta.mkdir(exist_ok=True)
print('Carpeta preparada:', carpeta)
''')
# Fuentes y licencias dentro del cuaderno: no dependen de una descarga externa.
buffer = io.BytesIO()
with zipfile.ZipFile(buffer, 'w', zipfile.ZIP_DEFLATED) as z:
    for fuente in sorted((raiz/'assets/fonts').iterdir()):
        if fuente.suffix in ('.ttf', '.txt'):
            z.write(fuente, str(fuente.relative_to(raiz)))
payload = base64.b64encode(buffer.getvalue()).decode()
agregar('markdown', '### Identidad ARQ / NUBE y ampliaciones del equipo\nSe incluyen fuentes con licencia OFL y módulos del Laboratorio de decisiones. Son ampliaciones sobre el material docente; no llaman a Gemini.')
agregar('code', "import base64, io, zipfile\ncontenido = base64.b64decode(" + repr(payload) + ")\nwith zipfile.ZipFile(io.BytesIO(contenido)) as z:\n    for nombre in z.namelist():\n        destino = carpeta / nombre\n        destino.parent.mkdir(parents=True, exist_ok=True)\n        destino.write_bytes(z.read(nombre))\nprint('Fuentes OFL preparadas para la interfaz y los diagramas.')\n")
for nombre in ['gemini_cliente.py','esquemas.py','catalogo.py','reglas.py','dibujo.py','entregables.py','decisiones.py','laboratorio.py','arquitecto.py','estilo.css','app.py']:
    agregar('markdown',f'### Crear `{nombre}`\nCódigo de esta versión del equipo; se debe conservar completo.')
    agregar('code',f'%%writefile /content/arquitecto-nube/{nombre}\n'+(raiz/nombre).read_text()+'\n')
agregar('markdown','### Paso 15 · verificar archivos\nResultado esperado: los diez módulos Python compilan. No usa API.')
agregar('code', '''import py_compile, sys
for archivo in carpeta.glob('*.py'):
    py_compile.compile(str(archivo), doraise=True)
    print('OK', archivo.name)
sys.path.insert(0, str(carpeta))
''')
agregar('markdown','### Paso 16 · probar reglas sin IA\nDebe mostrar 8 de 8 por presencia de categorías. No equivale a una auditoría de configuración.')
agregar('code', '''import reglas, dibujo
from IPython.display import display, Image
_, _, categorias = reglas.revisar_lista('Cloud Run\\nCloud SQL\\nSecret Manager\\nIAM\\nVPC\\nCloud Logging\\nCloud Build\\nAWS Budgets')
revision = reglas.revisar_practicas(categorias)
print('Presencia:', reglas.puntaje(revision))
componentes, flechas = reglas.leer_plantilla('Analítica por lotes')
display(Image(dibujo.diagrama_arquitectura('Referencia de analítica', componentes, flechas, 'Google Cloud')))
''')
agregar('markdown','### Paso 17 · abrir la aplicación\nAbra el enlace temporal de Gradio, pruebe la conexión y recorra las pestañas. Las sesiones y los archivos se pierden si Colab se desconecta. El enlace temporal no sustituye Render.')
agregar('code', '''import app
app.demo.queue(max_size=16, default_concurrency_limit=1).launch(share=True,
    theme=app.TEMA, css=app.CSS, show_error=False, footer_links=[])
''')
agregar('markdown','## Parte 3 · contenedor y paquete (pasos 18–21)\nSe guardan los archivos de despliegue. Docker se construye en Render o en un equipo con Docker; estas celdas solo escriben archivos.')
for nombre in ['requirements.txt','Dockerfile','.dockerignore','.gitignore','render.yaml','.env.example']:
    agregar('code',f'%%writefile /content/arquitecto-nube/{nombre}\n'+(raiz/nombre).read_text()+'\n')
agregar('code', '''import zipfile
from google.colab import files
nombres = ['app.py','arquitecto.py','gemini_cliente.py','esquemas.py','catalogo.py','reglas.py',
           'dibujo.py','entregables.py','decisiones.py','laboratorio.py','estilo.css','requirements.txt','Dockerfile','.dockerignore',
           '.gitignore','render.yaml','.env.example']
nombres += [str(p.relative_to(carpeta)) for p in (carpeta/'assets/fonts').glob('*') if p.is_file()]
assert all((carpeta/n).is_file() for n in nombres)
paquete = Path('/content/arquitecto-nube-equipo.zip')
with zipfile.ZipFile(paquete,'w',zipfile.ZIP_DEFLATED) as z:
    for nombre in nombres:
        z.write(carpeta/nombre,nombre)
print('Paquete sin secretos, con', len(nombres),'archivos. Descomprímalo antes de subir a GitHub.')
files.download(str(paquete))
''')
agregar('markdown', '''## Parte 4 · publicación (pasos 22–25, fuera de Colab)
- Descomprima el ZIP y suba el contenido a la raíz del repositorio GitHub.
- Cree el Web Service en Render, runtime Docker, plan **Free**, Dockerfile `./Dockerfile`.
- Configure `GEMINI_API_KEY` como secreto y `GEMINI_MODELO` como identificador comprobado. No copie la clave al repositorio.
- Abra la URL real asignada por Render, pruebe Gemini y las cuatro pestañas.
- Cierre Colab y compruebe la URL desde el celular. No active upgrades.

## Parte 5 · aplicación y mantenimiento (pasos 26–28)
- Diseñe el proyecto propio, explique decisiones y riesgos e itere la revisión a 8/8 justificando lo agregado.
- En RAG identifique el índice vectorial en tres nubes; en sensores pregunte por la caída de una zona y contraste la respuesta real.
- Compare la plantilla de esta app con Render. Cambie una frase visible en `app.py` y demuestre Auto-Deploy; ubique Rollback.
- Grabe el video con participación de los cuatro autores y entregue repositorio, URL, evidencias y enlace del video en Moodle.

**Pendiente de ejecución por el equipo:** este notebook se valida como archivo y su código se prueba en Python/Docker, pero no se ha ejecutado en una cuenta de Colab ni contra Gemini real desde esta entrega.
''')
nb={'nbformat':4,'nbformat_minor':5,'metadata':{'colab':{'provenance':[]},'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}},'cells':celdas}
(raiz/'Laboratorio_Arquitecto_Equipo.ipynb').write_text(json.dumps(nb,ensure_ascii=False,indent=2))
print('Notebook regenerado:',len(celdas),'celdas')
