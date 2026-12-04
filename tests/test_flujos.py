import json
from pathlib import Path
from types import SimpleNamespace
import zipfile

import nbformat
import pytest
from google.genai import errors

import arquitecto as a
import entregables
import gemini_cliente as gc
import reglas


def propuesta():
    componentes, flechas = reglas.leer_plantilla('Asistente con IA generativa (RAG)')
    return dict(titulo='Asistente universitario', resumen='Consultas a documentos públicos.', componentes=componentes,
        conexiones=[dict(origen=o, destino=d, accion=v) for o,d,v in flechas],
        decisiones=[dict(decision='Contenedor', alternativa='VM', por_que='Simplificar operación.')]*2,
        riesgos=['Cuotas','Calidad de respuestas'], pasos=['Cargar documentos','Validar acceso','Probar'])


def test_diseno_valida_guarda_y_cambia_nube_sin_consultar(monkeypatch):
    llamadas=[]
    def responder(*args, **kwargs):
        llamadas.append(args)
        return SimpleNamespace(parsed=None, text=json.dumps(propuesta()))
    monkeypatch.setattr(gc, 'preguntar', responder)
    resultado = a.disenar('Asistente con documentos de dominio público para estudiantes.', 'Bajo costo', 'AWS')
    estado = resultado[-1]
    assert estado['origen'] == 'gemini' and estado['historial'] == []
    assert 'Decisiones de diseño' in resultado[0]
    assert len(a.cambiar_nube(estado, 'Azure')) == 5
    assert len(llamadas) == 1


def test_error_nunca_filtra_secretos(monkeypatch):
    def fallar(*args, **kwargs):
        raise RuntimeError('https://proveedor/?key=NO_PUBLICAR_ESTA_CLAVE')
    monkeypatch.setattr(gc, 'preguntar', fallar)
    resultado = a.disenar('Analítica de ventas en archivos CSV diarios para veinte usuarios.', 'Bajo costo', 'Google Cloud')
    assert 'NO_PUBLICAR' not in resultado[0]
    assert resultado[-1]['origen'] == 'plantilla'
    assert 'sin IA' in resultado[0]


def test_json_invalido_usa_plantilla(monkeypatch):
    monkeypatch.setattr(gc, 'preguntar', lambda *args, **kwargs: SimpleNamespace(parsed=None,text='{"titulo": "incompleto"}'))
    r = a.disenar('Analítica de ventas en archivos CSV diarios.', 'Bajo costo', 'Google Cloud')
    assert r[-1]['origen'] == 'plantilla'
    assert 'Decisiones de diseño' not in r[0]


def test_chat_sin_contexto_no_consulta(monkeypatch):
    monkeypatch.setattr(gc, 'preguntar', lambda *args, **kwargs: pytest.fail('No debe consultar'))
    assert 'Primero' in a.conversar('¿Cómo escala?', None)[-1]


def test_chat_aislado_y_limite(monkeypatch):
    monkeypatch.setattr(gc, 'preguntar', lambda *args, **kwargs: SimpleNamespace(text='Respuesta de prueba, sin API real.'))
    c, f = reglas.leer_plantilla('Web o API con contenedores')
    primero = a._nuevo_diseno('A',c,f,'Resumen')
    otro = a._nuevo_diseno('B',c,f,'Resumen')
    estado=primero
    for i in range(10):
        vista, _, estado, contador = a.conversar('¿Cómo escala?', estado)
    assert len(estado['historial']) == 20
    assert primero['historial'] == otro['historial'] == []
    assert '10 preguntas' in a.conversar('Una más',estado)[-1]


def test_exportacion_notebook_ejecutable_sin_clave():
    c,f = reglas.leer_plantilla('Analítica por lotes')
    estado = a._nuevo_diseno('Ventas ficticias',c,f,'Referencia local')
    estado['historial'] = [{'role':'user','content':'CONVERSACION_PRIVADA'}]
    ruta = Path(entregables.exportar(estado,'Google Cloud'))
    with zipfile.ZipFile(ruta) as z:
        assert len(z.namelist()) == 8
        assert b'CONVERSACION_PRIVADA' not in z.read('arquitectura.json')
        assert json.loads(z.read('arquitectura.json'))['origen'] == 'plantilla'
        nb = nbformat.reads(z.read('revision.ipynb').decode(), as_version=4)
        nbformat.validate(nb)
        contexto = {}
        for celda in nb.cells:
            if celda.cell_type == 'code':
                exec(compile(celda.source,'revision.ipynb','exec'),contexto)
        assert 'flowchart LR' in z.read('diagrama.mmd').decode()


@pytest.fixture
def cliente_falso(monkeypatch):
    monkeypatch.setenv('GEMINI_API_KEY','clave-ficticia-no-real')
    monkeypatch.setattr(gc,'_contador', {'fecha':None, 'usadas':0})
    modelo=SimpleNamespace(generate_content=lambda **kwargs: SimpleNamespace(text='respuesta ficticia'))
    monkeypatch.setattr(gc,'_cliente',SimpleNamespace(models=modelo))
    return modelo


def test_clave_ausente_no_consume_cuota(monkeypatch):
    monkeypatch.delenv('GEMINI_API_KEY', raising=False)
    antes = gc.consultas_restantes()
    with pytest.raises(gc.ErrorGemini): gc.preguntar('Hola')
    assert gc.consultas_restantes() == antes


def test_cuota_local_concurrente(cliente_falso, monkeypatch):
    from concurrent.futures import ThreadPoolExecutor
    monkeypatch.setattr(gc, 'LIMITE_DIARIO', 3)
    def consulta(_):
        try: gc.preguntar('Prueba'); return True
        except gc.ErrorGemini: return False
    with ThreadPoolExecutor(max_workers=8) as pool:
        assert sum(pool.map(consulta, range(10))) == 3
    assert gc.consultas_restantes() == 0


def test_error_429_seguro(cliente_falso):
    def fallar(**kwargs):
        raise errors.ClientError(429, {'error': {'message':'SECRETO_NO_MOSTRAR'}})
    cliente_falso.generate_content=fallar
    with pytest.raises(gc.ErrorGemini, match='cuota') as error:
        gc.preguntar('prueba')
    assert 'SECRETO' not in str(error.value)


def test_reintento_servidor_cuenta_dos_intentos(cliente_falso, monkeypatch):
    llamadas=[]
    def responder(**kwargs):
        llamadas.append(1)
        if len(llamadas)==1: raise errors.ServerError(503, {'error':{'message':'saturado'}})
        return SimpleNamespace(text='ok')
    cliente_falso.generate_content=responder
    monkeypatch.setattr(gc.time,'sleep',lambda _:None)
    assert gc.preguntar('prueba').text == 'ok'
    assert gc._contador['usadas'] == 2
