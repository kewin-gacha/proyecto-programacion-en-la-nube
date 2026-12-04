"""Comprobar arranque HTTP y módulos publicados dentro del contenedor, sin API."""
import json
import os
import time
import urllib.request

url=os.getenv('APP_URL','http://127.0.0.1:7860/')
for intento in range(45):
    try:
        with urllib.request.urlopen(url+'config',timeout=4) as r:
            config=json.load(r)
        break
    except Exception:
        if intento==44:raise
        time.sleep(2)
assert 'ARQ / NUBE' in config['title']
labels={c.get('props',{}).get('label') for c in config['components'] if c.get('type')=='tabitem'}
assert {'Inicio','Diseñar','Plantillas','Revisar','Preguntar','Laboratorio'} <= labels, labels
print('HTTP 200 y seis espacios de trabajo disponibles en el contenedor.')
