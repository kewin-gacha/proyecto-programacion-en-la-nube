"""Prueba real de navegador, sin API. Requiere servidor activo y Playwright instalado."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path(__file__).resolve().parents[1] / 'docs' / 'evidencias'
out.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium', headless=True, args=['--no-sandbox'])
    page = browser.new_page(viewport={'width':1440,'height':1050}, device_scale_factor=1)
    errores=[]
    page.on('pageerror', lambda e: errores.append(str(e)))
    page.goto(os.getenv('APP_URL','http://127.0.0.1:7860/'),wait_until='domcontentloaded')
    page.get_by_role('heading',name='Arquitecto en la nube',exact=True).wait_for()
    page.screenshot(path=str(out/'01-inicio.png'),full_page=True)
    page.get_by_role('tab',name='Plantillas',exact=True).click()
    page.get_by_role('button',name='Usar esta plantilla en Preguntar',exact=True).wait_for()
    page.wait_for_timeout(1200)
    page.screenshot(path=str(out/'02-plantillas.png'),full_page=True)
    page.get_by_role('button',name='Usar esta plantilla en Preguntar',exact=True).click()
    page.get_by_text('Plantilla seleccionada.',exact=False).wait_for()
    page.get_by_role('tab',name='Preguntar',exact=True).click()
    page.get_by_text('Conversando sobre',exact=False).wait_for()
    page.get_by_placeholder('Escriba su pregunta y presione Enter').fill('¿Qué cambia si se cae una zona?')
    page.get_by_role('button',name='Enviar',exact=True).click()
    page.get_by_text('Falta configurar GEMINI_API_KEY',exact=False).wait_for()
    page.screenshot(path=str(out/'03-chat-sin-clave.png'),full_page=True)
    page.get_by_role('tab',name='Revisar',exact=True).click()
    page.get_by_role('textbox',name='Servicios de su arquitectura').fill('Cloud Run\nCloud SQL')
    page.get_by_role('button',name='Revisar arquitectura',exact=True).click()
    page.get_by_role('heading',name='Buenas prácticas: 2 de 8',exact=True).wait_for()
    page.get_by_role('textbox',name='Servicios de su arquitectura').fill('Cloud Run\nCloud SQL\nSecret Manager\nIAM\nVPC\nCloud Logging\nCloud Build\nAWS Budgets')
    page.get_by_role('button',name='Revisar arquitectura',exact=True).click()
    page.get_by_role('heading',name='Buenas prácticas: 8 de 8',exact=True).wait_for()
    page.screenshot(path=str(out/'04-revision-iteraciones.png'),full_page=True)
    page.get_by_role('tab',name='Diseñar',exact=True).click()
    page.get_by_role('textbox',name='Descripción del proyecto').fill('Una cooperativa recibe archivos CSV diarios de ventas y necesita un tablero de indicadores para veinte analistas.')
    page.get_by_role('button',name='Diseñar arquitectura',exact=True).click()
    page.get_by_text('Mientras tanto, se muestra',exact=False).wait_for(timeout=30000)
    page.screenshot(path=str(out/'05-respaldo-identificado.png'),full_page=True)
    page.get_by_role('button',name='Descargar expediente del diseño',exact=True).click()
    enlace=page.locator('a[href$="expediente-arquitectura.zip"]')
    enlace.wait_for(timeout=30000)
    with page.expect_download() as descarga:
        enlace.click()
    descarga.value.save_as(str(out/'expediente-descargado.zip'))
    page.set_viewport_size({'width':390,'height':844})
    page.get_by_role('tab',name='Inicio',exact=True).click()
    page.screenshot(path=str(out/'06-movil.png'),full_page=True)
    ancho = page.evaluate('({pantalla:innerWidth,contenido:document.documentElement.scrollWidth})')
    assert ancho['contenido'] <= ancho['pantalla']+2, ancho
    assert not errores, errores
    (out/'navegador.json').write_text(json.dumps({'resultado':'aprobado','errores_javascript':errores,'movil':ancho,'pruebas':['Inicio','Plantillas','Selección de contexto','Chat sin clave','Revisión 2/8 a 8/8','Respaldo explícito','Descarga ZIP','Móvil 390px'],'gemini_real':False},ensure_ascii=False,indent=2))
    browser.close()
print('Prueba de navegador completa.')
