import copy
import json
import zipfile
from pathlib import Path

import pytest
import decisiones as d


def test_matriz_neutra_no_inventa_ganador():
    r=d.evaluar_matriz(copy.deepcopy(d.MATRIZ_INICIAL))
    assert r['ganadores']==['Google Cloud','AWS','Azure']
    assert set(r['scores'].values())=={3.0}
    assert 'Empate' in d.resumen_matriz(r)


def test_preferencia_y_sensibilidad_reproducibles():
    tabla=copy.deepcopy(d.MATRIZ_INICIAL)
    for fila in tabla:fila[2:]=[5,1,3]
    r=d.evaluar_matriz(tabla)
    assert r['scores']=={'Google Cloud':5,'AWS':1,'Azure':3}
    assert all(s['ganadores']==['Google Cloud'] for s in r['sensibilidad'])


def test_retirar_criterio_cambia_preferencia():
    tabla=copy.deepcopy(d.MATRIZ_INICIAL)
    for fila in tabla:fila[1:]=[0,3,3,3]
    tabla[0][1:]=[5,5,1,1]
    tabla[1][1:]=[4,1,5,1]
    r=d.evaluar_matriz(tabla)
    assert r['ganadores']==['Google Cloud']
    assert r['sensibilidad'][0]['ganadores']==['AWS']


@pytest.mark.parametrize('valor',[float('nan'),float('inf'),0,6,True,None])
def test_puntuaciones_invalidas_se_rechazan(valor):
    tabla=copy.deepcopy(d.MATRIZ_INICIAL);tabla[0][2]=valor
    with pytest.raises(ValueError):d.evaluar_matriz(tabla)


def test_pesos_cero_y_criterios_alterados():
    tabla=copy.deepcopy(d.MATRIZ_INICIAL)
    for fila in tabla:fila[1]=0
    with pytest.raises(ValueError,match='peso'):d.evaluar_matriz(tabla)
    tabla=copy.deepcopy(d.MATRIZ_INICIAL);tabla[0][0]='Otro criterio'
    with pytest.raises(ValueError,match='orden'):d.evaluar_matriz(tabla)


def test_alcance_con_ciclo_y_nodo_desconectado():
    diseno={'componentes':[{'nombre':n} for n in 'ABCD'],'flechas':[('A','B','envía'),('B','C','procesa'),('C','A','responde')]}
    r=d.alcance_grafo(diseno,'A')
    assert [(x['componente'],x['saltos']) for x in r]==[('B',1),('C',2)]
    assert d.alcance_grafo(diseno,'D')==[]
    with pytest.raises(ValueError):d.alcance_grafo(diseno,'X')


def test_fuente_activa_no_incluye_conversacion():
    activo=d.resolver_fuente('Web o API con contenedores',None)
    activo['historial']=[{'content':'texto reservado de la conversación'}]
    assert 'historial' not in d.resolver_fuente('Diseño activo',activo)
    with pytest.raises(ValueError):d.resolver_fuente('Diseño activo',None)


def test_plan_presencia_no_equivale_a_configuracion():
    diseno=d.resolver_fuente('Web o API con contenedores',None)
    plan=d.plan_mejoras(diseno)
    assert len(plan)==8
    assert all(r['evidencia'] for r in plan)
    assert any('validar configuración' in r['presencia'] for r in plan)
    assert any(r['presencia']=='Categoría ausente' for r in plan)


def test_dossier_exporta_juicios_y_limites_sin_chat():
    diseno=d.resolver_fuente('Web o API con contenedores',None)
    diseno['historial']=[{'content':'NO_EXPORTAR_CHAT'}]
    ruta=Path(d.exportar_expediente(diseno,copy.deepcopy(d.MATRIZ_INICIAL),diseno['componentes'][0]['nombre'],'Supuesto del equipo: lotes diarios.'))
    with zipfile.ZipFile(ruta) as z:
        assert z.testzip() is None and len(z.namelist())==5
        payload=json.loads(z.read('decision.json'))
        assert 'NO_EXPORTAR_CHAT' not in json.dumps(payload)
        assert payload['decision']['ganadores']==d.NUBES
        assert 'No consulta cuentas' in payload['limite']
        assert 'Sensibilidad' in z.read('informe_decisiones.md').decode()
