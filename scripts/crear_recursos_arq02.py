"""Regenerar los gráficos de la PPT usando datos conservados y reglas locales; no llama a IA."""
from pathlib import Path
import json
import sys
import zipfile
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root))
import dibujo
import decisiones
out=root/'docs/entrega/arq02/recursos';out.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(root/'docs/evidencias/render/proyecto-ventas-gemini.zip') as z:
    diseno=json.loads(z.read('arquitectura.json'))
def guardar(nombre,archivo):
    p=Path(archivo);(out/nombre).write_bytes(p.read_bytes());p.unlink()
guardar('caso-ventas.png',dibujo.diagrama_arquitectura(diseno['titulo'],diseno['componentes'],diseno['flechas']))
referencia=decisiones.resolver_fuente('Web o API con contenedores',None)
alcance=decisiones.alcance_grafo(referencia,'API en contenedor')
guardar('alcance.png',dibujo.diagrama_arquitectura(referencia['titulo'],referencia['componentes'],referencia['flechas'],resaltados={'API en contenedor'}|{x['componente'] for x in alcance}))
guardar('matriz-neutra.png',dibujo.matriz_decision(decisiones.evaluar_matriz(decisiones.MATRIZ_INICIAL)['scores']))
print('Recursos regenerados sin API.')
