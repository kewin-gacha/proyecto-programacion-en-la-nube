"""Herramientas de decisión reproducibles. Sin llamadas a IA ni aprovisionamiento."""
from collections import deque
import csv
import html
import io
import json
import math
import tempfile
import zipfile
from pathlib import Path

import pandas as pd

from catalogo import NUBES, PLANTILLAS
import reglas

CRITERIOS = [
    'Ajuste al proyecto', 'Experiencia del equipo', 'Integración con datos',
    'Operación y recuperación', 'Control de costos',
]
MATRIZ_INICIAL = [[nombre, peso, 3, 3, 3] for nombre, peso in zip(CRITERIOS, [5, 4, 4, 5, 3])]
EVIDENCIAS = [
    'Demostrar lectura del secreto por la identidad del servicio, sin incluir la clave en el repositorio.',
    'Documentar roles mínimos y probar que una identidad no autorizada recibe acceso denegado.',
    'Mostrar rutas y reglas que restringen el acceso a los componentes internos.',
    'Ejecutar una prueba de carga o recuperación y registrar el resultado esperado frente al observado.',
    'Restaurar una copia de prueba y medir pérdida de datos y tiempo de recuperación.',
    'Provocar un error controlado y comprobar que genera un registro y una alerta útil.',
    'Identificar un commit, su resultado de CI y el despliegue asociado; documentar cómo volver atrás.',
    'Definir región, volúmenes, retención y umbrales; una alerta de presupuesto no detiene el gasto.',
]


def resolver_fuente(fuente, activo):
    if fuente == 'Diseño activo':
        if not activo or not activo.get('componentes'):
            raise ValueError('Primero genere un diseño o elija una referencia del catálogo.')
        return {k: activo[k] for k in ('titulo', 'componentes', 'flechas', 'origen') if k in activo}
    if fuente not in PLANTILLAS:
        raise ValueError('Seleccione una fuente del catálogo.')
    componentes, flechas = reglas.leer_plantilla(fuente)
    return {'titulo': fuente, 'componentes': componentes, 'flechas': flechas, 'origen': 'plantilla'}


def alcance_grafo(diseno, componente):
    """Nodos alcanzables siguiendo flechas, sin confundir conexiones con dependencias reales."""
    nombres = [c['nombre'] for c in diseno['componentes']]
    if componente not in nombres:
        raise ValueError('Seleccione un componente de la arquitectura cargada.')
    adyacentes = {nombre: set() for nombre in nombres}
    for origen, destino, _ in diseno['flechas']:
        if origen in adyacentes and destino in adyacentes:
            adyacentes[origen].add(destino)
    distancias, pendientes = {componente: 0}, deque([componente])
    while pendientes:
        origen = pendientes.popleft()
        for destino in sorted(adyacentes[origen]):
            if destino not in distancias:
                distancias[destino] = distancias[origen] + 1
                pendientes.append(destino)
    return [{'componente': n, 'saltos': distancias[n],
             'relacion': 'Conexión directa' if distancias[n] == 1 else 'Ruta indirecta'}
            for n in nombres if n != componente and n in distancias]


def plan_mejoras(diseno):
    revision = reglas.revisar_practicas([c['categoria'] for c in diseno['componentes']])
    prioridades = ['P0', 'P0', 'P1', 'P1', 'P1', 'P1', 'P2', 'P2']
    filas = []
    for r, prioridad, evidencia in zip(revision, prioridades, EVIDENCIAS):
        filas.append({'prioridad': prioridad, 'pilar': r['pilar'], 'control': r['practica'],
            'presencia': 'Presente: validar configuración' if r['cumple'] else 'Categoría ausente',
            'accion': 'Verificar la configuración; el nombre del servicio no es evidencia.' if r['cumple'] else r['sugerencia'],
            'evidencia': evidencia})
    return filas


def _numero(valor, minimo, maximo, nombre):
    if isinstance(valor, bool):
        raise ValueError(f'{nombre}: ingrese un número, no un valor lógico.')
    try:
        numero = float(valor)
    except (ValueError, TypeError):
        raise ValueError(f'{nombre}: complete todos los valores numéricos.') from None
    if not math.isfinite(numero) or not minimo <= numero <= maximo:
        raise ValueError(f'{nombre}: use un valor entre {minimo} y {maximo}.')
    return numero


def evaluar_matriz(tabla):
    if isinstance(tabla, pd.DataFrame):
        tabla = tabla.values.tolist()
    if tabla is None or len(tabla) != len(CRITERIOS):
        raise ValueError('Conserve los cinco criterios de la matriz.')
    filas = []
    for criterio, fila in zip(CRITERIOS, tabla):
        if len(fila) != 5 or fila[0] != criterio:
            raise ValueError('Conserve los nombres y el orden de los criterios; edite pesos y puntuaciones.')
        filas.append([criterio, _numero(fila[1], 0, 5, 'Peso')] +
                     [_numero(x, 1, 5, 'Puntuación') for x in fila[2:]])
    suma = sum(f[1] for f in filas)
    if suma == 0:
        raise ValueError('Al menos un criterio debe tener un peso mayor que cero.')
    def puntajes(excluir=None):
        usadas = [f for i, f in enumerate(filas) if i != excluir]
        total = sum(f[1] for f in usadas)
        if not total:
            return None
        return {n: sum(f[1]*f[j+2] for f in usadas)/total for j,n in enumerate(NUBES)}
    scores = puntajes()
    mejor = max(scores.values())
    ganadores = [n for n in NUBES if math.isclose(scores[n], mejor, abs_tol=1e-9)]
    sensibilidad = []
    for i,fila in enumerate(filas):
        parciales = puntajes(i)
        if parciales is None:
            sensibilidad.append({'sin_criterio': fila[0], 'ganadores': [], 'disponible': False})
            continue
        maximo = max(parciales.values())
        sensibilidad.append({'sin_criterio': fila[0], 'ganadores': [n for n in NUBES if math.isclose(parciales[n],maximo,abs_tol=1e-9)], 'disponible': True})
    return {'metodo': 'suma(peso × puntuación) / suma(pesos)', 'escala': '1 a 5',
            'scores': scores, 'ganadores': ganadores, 'sensibilidad': sensibilidad,
            'matriz': filas, 'origen': 'Juicios del equipo; no son benchmarks ni precios de mercado.'}


def resumen_matriz(resultado):
    tabla = pd.DataFrame([[n, f"{resultado['scores'][n]:.2f} / 5"] for n in NUBES], columns=['Nube','Puntuación ponderada'])
    if len(resultado['ganadores']) > 1:
        conclusion = '**Empate.** Estos juicios no distinguen una nube preferida. Revise los criterios y documente las diferencias reales.'
    else:
        ganador = resultado['ganadores'][0]
        casos = [s for s in resultado['sensibilidad'] if s['disponible']]
        estable = sum(s['ganadores'] == [ganador] for s in casos)
        conclusion = (f'**Preferencia bajo estos juicios: {ganador}.** Se mantiene como ganador único en '
                      f'{estable} de {len(casos)} escenarios al retirar un criterio. Esto no es una probabilidad ni una garantía.')
    sensibilidad = pd.DataFrame([[s['sin_criterio'], ', '.join(s['ganadores']) if s['disponible'] else 'Sin peso restante']
                                 for s in resultado['sensibilidad']], columns=['Al retirar','Preferencia resultante'])
    return ('### Decisión trazable\n' + reglas.a_markdown(tabla) + '\n\n' + conclusion +
            '\n\n**Sensibilidad:** se retira un criterio por vez y se recalculan los pesos restantes.\n\n' +
            reglas.a_markdown(sensibilidad) + '\n\nEvaluación subjetiva del equipo, no benchmarking. No equivale a una cotización de servicios.')


def exportar_expediente(diseno, tabla, componente, notas=''):
    if not diseno:
        raise ValueError('Cargue una arquitectura en el laboratorio antes de exportar.')
    if len(notas or '') > 3000:
        raise ValueError('Use hasta 3000 caracteres para la justificación.')
    diseno = {k: diseno[k] for k in ('titulo','componentes','flechas','origen') if k in diseno}
    resultado = evaluar_matriz(tabla)
    alcance = alcance_grafo(diseno, componente)
    plan = plan_mejoras(diseno)
    notas = reglas.ocultar_datos(notas or '')[0]
    payload = {'arquitectura': diseno, 'decision': resultado, 'componente_examinado': componente,
               'alcance_por_flechas': alcance, 'plan': plan, 'justificacion_equipo': notas,
               'limite': 'Análisis conceptual. No consulta cuentas, no prueba disponibilidad y no crea recursos.'}
    md = (f'# Expediente de decisiones / {diseno["titulo"]}\n\n' + resumen_matriz(resultado) +
          '\n\n## Justificación del equipo\n' + (notas or 'Pendiente de completar por el equipo.') +
          f'\n\n## Alcance por conexiones / {componente}\n' + reglas.a_markdown(pd.DataFrame(alcance,columns=['componente','saltos','relacion'])) +
          '\n\nUna ruta dibujada no prueba una dependencia de ejecución, una falla real ni ausencia de redundancia.\n\n## Plan de validación\n' +
          reglas.a_markdown(pd.DataFrame(plan)) + '\n\n' + payload['limite'])
    directorio = Path(tempfile.mkdtemp(prefix='decision-'))
    destino = directorio/'expediente-decisiones.zip'
    import dibujo
    imagen = Path(dibujo.diagrama_arquitectura(diseno['titulo'],diseno['componentes'],diseno['flechas']))
    def csv_seguro(filas):
        frame = pd.DataFrame(filas)
        frame = frame.map(lambda x: "'"+x if isinstance(x,str) and x.startswith(('=','+','-','@','\t','\r')) else x)
        return frame.to_csv(index=False)
    try:
        with zipfile.ZipFile(destino,'w',zipfile.ZIP_DEFLATED) as z:
            z.writestr('informe_decisiones.md', md)
            z.writestr('decision.json', json.dumps(payload,ensure_ascii=False,indent=2))
            z.writestr('plan_validacion.csv', csv_seguro(plan))
            z.writestr('alcance.csv', csv_seguro(alcance))
            z.write(imagen,'arquitectura.png')
    finally:
        imagen.unlink(missing_ok=True)
    return str(destino)
