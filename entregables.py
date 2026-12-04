"""Expediente descargable por solicitud. No publica ni ejecuta recursos de nube."""
import csv
import datetime
import io
import json
import tempfile
import zipfile
from pathlib import Path

import gradio as gr

import dibujo
import reglas


def mermaid(diseno, nube):
    # IDs propios y etiquetas escapadas: el texto del usuario nunca es código Mermaid.
    def etiqueta(texto):
        return str(texto).replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;').replace('\n', ' ')
    ids = {c['nombre']: f'n{i}' for i, c in enumerate(diseno['componentes'])}
    lineas = ['flowchart LR']
    for c in diseno['componentes']:
        servicio = reglas.nombre_servicio(c['categoria'], nube) if c['categoria'] != 'Externo' else 'Externo'
        lineas.append(f'  {ids[c["nombre"]]}["{etiqueta(c["nombre"])} · {etiqueta(servicio)}"]')
    for origen, destino, accion in diseno['flechas']:
        lineas.append(f'  {ids[origen]} -->|"{etiqueta(accion)}"| {ids[destino]}')
    return '\n'.join(lineas)


def notebook(diseno, revision):
    def celda(tipo, contenido):
        salida = {'cell_type': tipo, 'metadata': {}, 'source': contenido.splitlines(True),
                  'id': f'celda-{len(celdas)}'}
        if tipo == 'code':
            salida.update(execution_count=None, outputs=[])
        celdas.append(salida)
    celdas = []
    celda('markdown', '# ' + diseno['titulo'] + '\n\nCuaderno de revisión de la arquitectura. '
          'No despliega infraestructura, no necesita claves y no llama a Gemini.\n\nOrigen: ' + diseno.get('origen', 'plantilla')
          + '\n\n' + diseno.get('texto', ''))
    # JSON como literal de Python: repr impide que el contenido del diseño se ejecute.
    contenido = json.dumps({'componentes': diseno['componentes'], 'flechas': diseno['flechas'], 'revision': revision}, ensure_ascii=False)
    celda('code', 'import json\narquitectura = json.loads(' + repr(contenido) + ')\n'
          'print("Componentes:", len(arquitectura["componentes"]))\n'
          'print("Prácticas presentes:", sum(r["cumple"] for r in arquitectura["revision"]), "de 8")')
    celda('markdown', '## Validar las relaciones\nVerificar extremos existentes no demuestra que el flujo resuelva el problema. Revise cada conexión.')
    celda('code', 'nombres = {c["nombre"] for c in arquitectura["componentes"]}\n'
          'assert all(o in nombres and d in nombres for o, d, _ in arquitectura["flechas"])\n'
          'for origen, destino, accion in arquitectura["flechas"]:\n'
          '    print(f"{origen} → {destino}: {accion}")')
    celda('markdown', '## Defender la propuesta\n1. ¿Qué alternativa descartamos y por qué?\n'
          '2. ¿Qué ocurre si falla una zona?\n3. ¿Cómo probamos recuperación y mínimo privilegio?\n'
          '4. ¿Qué volumen, región y política de retención usaremos para estimar costos?\n\n'
          'Un 8/8 solo indica categorías presentes. Los servicios del diagrama pueden generar costos; no se aprovisiona nada desde este cuaderno.')
    return {'nbformat': 4, 'nbformat_minor': 5, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}, 'cells': celdas}


def exportar(diseno, nube):
    if not diseno or not diseno.get('componentes'):
        raise gr.Error('Primero genere un diseño o seleccione una plantilla.')
    componentes = diseno['componentes']
    revision = reglas.revisar_practicas([c['categoria'] for c in componentes])
    generado = datetime.datetime.now(datetime.timezone.utc).isoformat()
    informe = (f'# {diseno["titulo"]}\n\nOrigen: **{diseno.get("origen", "plantilla")}** · Nube: {nube}\n\n'
        + diseno.get('informe', diseno.get('texto', '')) + '\n\n## Equivalencias multinube\n'
        + reglas.a_markdown(reglas.tabla_multinube(componentes)) + '\n\n## Revisión de presencia\n'
        + reglas.tabla_practicas(revision) + '\n\n**Limitación:** no se comprueban configuraciones, IAM, backups ni tolerancia real a fallos.\n\n'
        + '## Cómo cobra\n' + reglas.a_markdown(reglas.tabla_cobro(componentes, nube))
        + '\n\nNo es una cotización. Confirme precios y disponibilidad en las fuentes oficiales.\n\n'
        + '## Diagrama editable\n```mermaid\n' + mermaid(diseno, nube) + '\n```\n')
    publico = {k: v for k, v in diseno.items() if k != 'historial'}
    publico.update(nube=nube, revision=revision, generado_utc=generado)
    directorio = Path(tempfile.mkdtemp(prefix='expediente-'))
    destino = directorio / 'expediente-arquitectura.zip'
    png = Path(dibujo.diagrama_arquitectura(diseno['titulo'], componentes, diseno['flechas'], nube))
    def csv_seguro(tabla):
        # Neutraliza fórmulas al abrir CSV en Excel/Sheets.
        copia = tabla.map(lambda x: "'" + x if isinstance(x, str) and x.startswith(('=', '+', '-', '@', '\t', '\r')) else x)
        return copia.to_csv(index=False)
    try:
        with zipfile.ZipFile(destino, 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('informe.md', reglas.ocultar_datos(informe)[0])
            z.writestr('arquitectura.json', json.dumps(publico, ensure_ascii=False, indent=2))
            z.writestr('diagrama.mmd', mermaid(diseno, nube))
            z.write(png, 'diagrama.png')
            z.writestr('equivalencias.csv', csv_seguro(reglas.tabla_multinube(componentes)))
            z.writestr('cobro.csv', csv_seguro(reglas.tabla_cobro(componentes, nube)))
            z.writestr('revision.ipynb', json.dumps(notebook(diseno, revision), ensure_ascii=False, indent=2))
            z.writestr('LEEME.txt', 'Abra informe.md y diagrama.png. Suba revision.ipynb a Colab y guarde una copia en Drive.\n'
                       'Este expediente es una propuesta de diseño; no acredita despliegue ni configuración de servicios.\n'
                       'La conversación no está incluida. Los archivos son temporales: descargue su copia.\n')
    finally:
        png.unlink(missing_ok=True)
    return str(destino)
