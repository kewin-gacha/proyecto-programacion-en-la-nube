"""Verificar contraste de lectura en los temas claro y oscuro (Playwright opcional)."""
import base64
import hashlib
import json
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

url = os.getenv('APP_URL', 'http://127.0.0.1:7864/')
salida = Path(os.getenv('EVIDENCIAS_DIR', '/workspace/revision/temas'))
salida.mkdir(parents=True, exist_ok=True)
argumentos = ['--no-sandbox']
if url.startswith('https://') and os.getenv('CODEX_PROXY_CERT'):
    from cryptography import x509
    from cryptography.hazmat.primitives import serialization
    cert = x509.load_pem_x509_certificate(Path(os.environ['CODEX_PROXY_CERT']).read_bytes())
    spki = cert.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    argumentos.append('--ignore-certificate-errors-spki-list=' + base64.b64encode(hashlib.sha256(spki).digest()).decode())


def luminancia(rgb):
    canales = [v / 255 for v in rgb[:3]]
    lineales = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in canales]
    return sum(a * b for a, b in zip(lineales, [.2126, .7152, .0722]))


lectura = '''(e) => {
 const color = s => (s.match(/[\\d.]+/g) || []).map(Number);
 let fondo = [255,255,255];
 for(let n=e; n; n=n.parentElement) {
   const c=color(getComputedStyle(n).backgroundColor);
   if(c.length>=3 && (c.length===3 || c[3]===1)) { fondo=c; break; }
 }
 return {texto:e.innerText.slice(0,70),frente:color(getComputedStyle(e).color),fondo};
}'''
registro = []
with sync_playwright() as p:
    navegador = p.chromium.launch(executable_path='/usr/bin/chromium', headless=True, args=argumentos)
    for tema in ['light', 'dark']:
        pagina = navegador.new_page(viewport={'width':1440,'height':1050}, color_scheme=tema)
        pagina.goto(url + ('&' if '?' in url else '?') + '__theme=' + tema, wait_until='domcontentloaded', timeout=90000)
        pagina.get_by_role('button',name='Probar conexión con Gemini',exact=True).wait_for(timeout=90000)
        for tab in ['Inicio', 'Diseñar', 'Plantillas', 'Revisar', 'Preguntar', 'Laboratorio']:
            pagina.get_by_role('tab',name=tab,exact=True).click()
            pagina.wait_for_timeout(250)
            seleccion = pagina.locator('.hero-title p, .hero-system .micro, .panel-heading b, .hero-authors>span, .section-lead h2, .prose p, .prose th, .prose td, .prose h2, .prose h3, .metrica strong, .metrica span, button[role="tab"], button.primary')
            for elemento in seleccion.all():
                if not elemento.is_visible() or not elemento.inner_text().strip():
                    continue
                datos = elemento.evaluate(lectura)
                a,b = sorted([luminancia(datos['frente']),luminancia(datos['fondo'])])
                ratio = (b+.05)/(a+.05)
                registro.append({'tema':tema,'pestana':tab,**datos,'contraste':round(ratio,2)})
                assert ratio >= 4.5, registro[-1]
        pagina.get_by_role('tab',name='Inicio',exact=True).click()
        pagina.screenshot(path=str(salida/f'inicio-{tema}.png'),full_page=True)
        pagina.set_viewport_size({'width':390,'height':844})
        pagina.screenshot(path=str(salida/f'movil-{tema}.png'),full_page=True)
        assert pagina.evaluate('document.documentElement.scrollWidth <= innerWidth + 2')
        pagina.close()
    navegador.close()
(salida/'contraste.json').write_text(json.dumps(registro,ensure_ascii=False,indent=2))
print(f'{len(registro)} comprobaciones de contraste aprobadas en seis pestañas y dos temas; vistas de 1440 y 390 px.')
