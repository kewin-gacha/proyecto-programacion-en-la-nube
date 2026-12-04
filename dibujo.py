"""
Funciones de dibujo del Arquitecto en la nube: convierten datos en imágenes PNG con Matplotlib.

Regla de diseño de la app: Gemini describe y la app dibuja.
"""
import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/arquitecto-matplotlib")
import tempfile
import textwrap
import threading
from functools import wraps

import matplotlib
matplotlib.use("Agg")                 # dibuja sin pantalla (servidor)
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
from matplotlib import font_manager
from pathlib import Path
import math

for _archivo in (Path(__file__).parent / "assets/fonts").glob("*.ttf"):
    font_manager.fontManager.addfont(str(_archivo))
_TITULO = "Barlow Condensed" if (Path(__file__).parent/"assets/fonts/BarlowCondensed-Bold.ttf").exists() else "DejaVu Sans"
_MONO = "IBM Plex Mono" if (Path(__file__).parent/"assets/fonts/IBMPlexMono-Regular.ttf").exists() else "DejaVu Sans Mono"
_PAPEL, _NEGRO, _NARANJA = "#f0eee7", "#111111", "#ff5b05"

from catalogo import CAPAS, CATEGORIAS
from reglas import nombre_servicio


_bloqueo_dibujo = threading.RLock()


def _serializar(funcion):
    @wraps(funcion)
    def ejecutar(*args, **kwargs):
        # Matplotlib mantiene estado global: dos sesiones no deben dibujar a la vez.
        with _bloqueo_dibujo:
            return funcion(*args, **kwargs)
    return ejecutar


def _guardar(fig):
    """Guarda la figura en un PNG temporal y devuelve su ruta."""
    archivo = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
    archivo.close()
    fig.savefig(archivo.name, dpi=150, bbox_inches="tight", pad_inches=0.4)   # margen para la etiqueta de Gradio
    plt.close(fig)
    return archivo.name


def _niveles(nombres, flechas):
    """Ubica cada componente en una columna: los que no reciben flechas van a la izquierda."""
    # Agrupar componentes fuertemente conexos evita niveles artificiales en ciclos.
    adyacentes = {n: [d for o, d, _ in flechas if o == n] for n in nombres}
    indices, bajos, pila, activos, grupos = {}, {}, [], set(), []
    def visitar(n):
        indices[n] = bajos[n] = len(indices)
        pila.append(n)
        activos.add(n)
        for destino in adyacentes[n]:
            if destino not in indices:
                visitar(destino)
                bajos[n] = min(bajos[n], bajos[destino])
            elif destino in activos:
                bajos[n] = min(bajos[n], indices[destino])
        if bajos[n] == indices[n]:
            grupo = []
            while True:
                otro = pila.pop()
                activos.remove(otro)
                grupo.append(otro)
                if otro == n:
                    break
            grupos.append(grupo)
    for n in nombres:
        if n not in indices:
            visitar(n)
    grupo_de = {n: i for i, grupo in enumerate(grupos) for n in grupo}
    niveles = {i: 0 for i in range(len(grupos))}
    aristas = {(grupo_de[o], grupo_de[d]) for o, d, _ in flechas if grupo_de[o] != grupo_de[d]}
    for _ in grupos:
        for origen, destino in aristas:
            niveles[destino] = max(niveles[destino], niveles[origen] + 1)
    return {n: niveles[grupo_de[n]] for n in nombres}


@_serializar
def diagrama_arquitectura(titulo, componentes, flechas, nube="Google Cloud", resaltados=None):
    """Plano técnico numerado. Los flujos se detallan fuera de las cajas para evitar solapamientos."""
    if not componentes:
        raise ValueError("El diagrama necesita al menos un componente.")
    resaltados = set(resaltados or [])
    nombres = [c["nombre"] for c in componentes]
    categorias = {c["nombre"]:c["categoria"] for c in componentes}
    niveles = _niveles(nombres, flechas)
    columnas = {}
    for nombre in nombres:
        columnas.setdefault(niveles[nombre],[]).append(nombre)
    orden = {nivel:i for i,nivel in enumerate(sorted(columnas))}
    filas = max(map(len,columnas.values()))
    ancho, alto, paso_x, paso_y = 3.0, 1.28, 4.5, 2.0
    posicion = {}
    for nivel, grupo in columnas.items():
        for fila,nombre in enumerate(grupo):
            posicion[nombre]=(orden[nivel]*paso_x,-fila*paso_y-(filas-len(grupo))*paso_y/2)
    flujos = max(math.ceil(len(flechas)/2),1)
    fig = plt.figure(figsize=(max(len(columnas)*3.5,10),max(filas*1.6+3.5+flujos*.2,6)))
    fig.patch.set_facecolor(_PAPEL)
    ax = fig.add_axes([.04,.29,.92,.49]);ax.set_facecolor(_PAPEL)
    fig.text(.04,.95,'ARQ / NUBE     —     PLANO DE ARQUITECTURA',fontfamily=_MONO,fontsize=9,color=_NEGRO)
    fig.text(.96,.95,nube.upper(),ha='right',fontfamily=_MONO,fontsize=9,color=_NEGRO)
    fig.text(.04,.86,textwrap.shorten(titulo,80,placeholder='…'),fontfamily=_TITULO,fontsize=21,fontweight='bold',color=_NEGRO)
    for i,nombre in enumerate(nombres,1):
        x,y=posicion[nombre];resaltado=nombre in resaltados
        ax.add_patch(Rectangle((x,y-alto/2),ancho,alto,facecolor=_NEGRO,edgecolor=_NARANJA if resaltado else '#77746e',lw=2.5 if resaltado else .8,zorder=3))
        ax.add_patch(Rectangle((x,y+alto/2-.22),.45,.22,facecolor=_NARANJA,edgecolor='none',zorder=4))
        ax.text(x+.225,y+alto/2-.11,f'{i:02}',fontfamily=_MONO,fontsize=6.5,ha='center',va='center',color=_NEGRO,zorder=5)
        ax.text(x+.16,y+.12,'\n'.join(textwrap.wrap(nombre,24)[:2]),fontfamily=_TITULO,fontweight='bold',fontsize=11.5,color='white',va='center',zorder=5)
        servicio = nombre_servicio(categorias[nombre],nube,corto=True) if categorias[nombre]!='Externo' else 'FUERA DE LA NUBE'
        ax.text(x+.16,y-.39,textwrap.shorten(servicio,32,placeholder='…'),fontfamily=_MONO,fontsize=6.7,color='#c8c5bd',va='center',zorder=5)
    minimo_y=min(y for x,y in posicion.values());maximo_y=max(y for x,y in posicion.values())
    rail_min=minimo_y-1.5
    for i,(origen,destino,accion) in enumerate(flechas,1):
        x1,y1=posicion[origen];x2,y2=posicion[destino]
        if x2>x1 and x2-x1 < paso_x*1.5:
            medio=x1+ancho+.35+(i%3)*.25
            puntos=[(x1+ancho,y1),(medio,y1),(medio,y2),(x2,y2)]
            etiqueta=(medio,(y1+y2)/2)
        elif x1==x2:
            medio=x1+ancho+.4+(i%3)*.25
            puntos=[(x1+ancho,y1),(medio,y1),(medio,y2),(x2+ancho,y2)]
            etiqueta=(medio,(y1+y2)/2)
        else:
            rail=minimo_y-1.1-(i%3)*.35;rail_min=min(rail_min,rail)
            puntos=[(x1+ancho/2,y1-alto/2),(x1+ancho/2,rail),(x2+ancho/2,rail),(x2+ancho/2,y2-alto/2)]
            etiqueta=((x1+x2+ancho)/2,rail)
        color=_NARANJA if origen in resaltados and destino in resaltados else '#716c63'
        ax.plot([p[0] for p in puntos],[p[1] for p in puntos],color=color,lw=1.2,zorder=1)
        ax.add_patch(FancyArrowPatch(puntos[-2],puntos[-1],arrowstyle='-|>',mutation_scale=10,color=color,lw=1.2,zorder=2))
        ax.text(*etiqueta,f'R{i:02}',fontsize=6.5,fontfamily=_MONO,ha='center',va='center',color=_NEGRO,
                bbox=dict(facecolor=_PAPEL,edgecolor=color,pad=1.5),zorder=6)
    ax.set_xlim(-.3,max(x for x,y in posicion.values())+ancho+1.25)
    ax.set_ylim(rail_min-.2,maximo_y+alto);ax.axis('off')
    fig.text(.04,.24,'MANIFIESTO DE FLUJOS / '+str(len(flechas)).zfill(2),fontfamily=_MONO,fontsize=8,color=_NEGRO)
    for i,(o,d,a) in enumerate(flechas):
        col=i%2;fila=i//2
        texto=f'R{i+1:02}  {o} → {d} / {a}'
        fig.text(.04+col*.48,.205-fila*.026,textwrap.shorten(texto,85,placeholder='…'),fontfamily=_MONO,fontsize=6.2,color=_NEGRO)
    fig.text(.04,.025,'CONEXIONES CONCEPTUALES / NO ACREDITA RECURSOS DESPLEGADOS',fontfamily=_MONO,fontsize=7,color='#56524c')
    return _guardar(fig)


@_serializar
def grafico_practicas(revision):
    pilares=list(dict.fromkeys(r['pilar'] for r in revision))
    cumple=[sum(r['cumple'] for r in revision if r['pilar']==p) for p in pilares]
    total=[sum(r['pilar']==p for r in revision) for p in pilares]
    fig,ax=plt.subplots(figsize=(8,3.5));fig.patch.set_facecolor(_PAPEL);ax.set_facecolor(_PAPEL)
    ax.barh(pilares,total,color='#d6d2c8',height=.55)
    ax.barh(pilares,cumple,color=_NARANJA,height=.55)
    for i,(c,t) in enumerate(zip(cumple,total)):
        ax.text(t+.08,i,f'{c}/{t}',va='center',fontfamily=_MONO,fontsize=10,color=_NEGRO)
    ax.set_xlim(0,max(total)+.65);ax.invert_yaxis();ax.set_xticks([])
    ax.set_title(f'PRESENCIA / {sum(cumple):02} DE {sum(total):02}',loc='left',fontfamily=_TITULO,fontweight='bold',fontsize=20,pad=18,color=_NEGRO)
    ax.tick_params(axis='y',length=0,labelsize=10,colors=_NEGRO)
    for spine in ax.spines.values():spine.set_visible(False)
    fig.text(.02,.01,'NARANJA: PRESENTE / GRIS: AUSENTE — NO VALIDA CONFIGURACIÓN',fontfamily=_MONO,fontsize=7,color='#56524c')
    fig.tight_layout(rect=[0,.06,1,1])
    return _guardar(fig)


@_serializar
def matriz_decision(scores):
    fig,ax=plt.subplots(figsize=(8,3.5));fig.patch.set_facecolor(_PAPEL);ax.set_facecolor(_PAPEL)
    nombres=list(scores);valores=list(scores.values());mejor=max(valores)
    ax.barh(nombres,[5]*len(nombres),color='#d6d2c8',height=.48)
    ax.barh(nombres,valores,color=[_NARANJA if abs(v-mejor)<1e-9 else _NEGRO for v in valores],height=.48)
    for i,v in enumerate(valores):ax.text(v+.08,i,f'{v:.2f}',va='center',fontfamily=_MONO,fontsize=10,color=_NEGRO)
    ax.set_xlim(0,5.7);ax.invert_yaxis();ax.set_xticks([1,2,3,4,5]);ax.tick_params(axis='both',length=0,labelsize=10,colors=_NEGRO)
    ax.set_title('DECISIÓN / JUICIOS DEL EQUIPO',loc='left',fontfamily=_TITULO,fontweight='bold',fontsize=20,pad=18,color=_NEGRO)
    for spine in ax.spines.values():spine.set_visible(False)
    fig.text(.02,.01,'ESCALA 1–5 / NO ES BENCHMARKING NI ESTIMACIÓN DE PRECIO',fontfamily=_MONO,fontsize=7,color='#56524c')
    fig.tight_layout(rect=[0,.06,1,1])
    return _guardar(fig)
