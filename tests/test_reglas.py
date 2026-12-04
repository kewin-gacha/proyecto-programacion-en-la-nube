from pathlib import Path
import pytest
import dibujo
import reglas
from catalogo import NUBES, PLANTILLAS


@pytest.mark.parametrize('servicio,categoria', [
    ('Cloud Run', 'Contenedores sin servidor'),
    ('Amazon S3', 'Almacenamiento de objetos'),
    ('Azure Key Vault', 'Gestión de secretos'),
    ('CloudWatch Logs', 'Registros (logs)'),
    ('servicio-inventado-xyz', None),
])
def test_reconocimiento_multinube(servicio, categoria):
    assert reglas.reconocer_servicio(servicio) == categoria


def test_filtro_privado_y_secretos():
    texto = 'correo ficticio prueba@example.org teléfono 3001234567 token=' + 'X'*30 + ' github_pat_' + 'x'*30
    limpio, n = reglas.ocultar_datos(texto)
    assert 'example.org' not in limpio and '3001234567' not in limpio
    assert 'X'*30 not in limpio and 'github_pat_' not in limpio
    assert n == 4


def test_reparacion_de_grafo_y_extremos():
    componentes, flechas, notas = reglas.limpiar_arquitectura([
        {'nombre':'API','categoria':'Cloud Run'},
        {'nombre':'API','categoria':'Cloud Run'},
        {'nombre':'Origen','categoria':'servicio inventado'},
    ], [
        {'origen':'api','destino':'Origen','accion':'lee'},
        {'origen':'API','destino':'Fantasma','accion':'lee'},
    ])
    assert len(componentes) == 2
    assert componentes[0]['categoria'] == 'Contenedores sin servidor'
    assert componentes[1]['categoria'] == 'Externo'
    assert flechas == [('API', 'Origen', 'lee')]
    assert len(notas) >= 2


def test_ocho_comprobaciones_sin_asegurar_configuracion():
    _, _, categorias = reglas.revisar_lista('Cloud Run\nCloud SQL\nSecret Manager\nIAM\nVPC\nCloud Logging\nCloud Build\nAWS Budgets')
    revision = reglas.revisar_practicas(categorias)
    assert len(revision) == 8 and all(r['cumple'] for r in revision)
    assert not any(r['cumple'] for r in reglas.revisar_practicas([]))


@pytest.mark.parametrize('nombre', list(PLANTILLAS))
@pytest.mark.parametrize('nube', NUBES)
def test_todas_las_plantillas_se_dibujan(nombre, nube):
    componentes, flechas = reglas.leer_plantilla(nombre)
    assert all(c['categoria'] in reglas.CATEGORIAS for c in componentes)
    nombres = {c['nombre'] for c in componentes}
    assert all(o in nombres and d in nombres for o,d,_ in flechas)
    png = Path(dibujo.diagrama_arquitectura(nombre, componentes, flechas, nube))
    assert png.read_bytes().startswith(b'\x89PNG')
    png.unlink()


def test_ciclo_no_crea_columnas_fantasma():
    niveles = dibujo._niveles(['a','b','c'], [('a','b','escribe'),('b','a','responde'),('b','c','envía')])
    assert niveles['a'] == niveles['b'] == 0
    assert niveles['c'] == 1


def test_limites_de_revision():
    with pytest.raises(ValueError):
        reglas.revisar_lista('Cloud Run\n'*101)
