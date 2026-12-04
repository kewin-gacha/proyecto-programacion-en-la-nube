"""Contrato de respuesta de Gemini; se vuelve a validar antes de usarlo."""
from pydantic import BaseModel, Field


class Componente(BaseModel):
    nombre: str = Field(min_length=1, max_length=40, description="Nombre corto y único del componente")
    categoria: str = Field(min_length=1, max_length=100, description="Categoría exacta del catálogo")
    funcion: str = Field(max_length=500, description="Función concreta del componente")


class Conexion(BaseModel):
    origen: str = Field(min_length=1, max_length=40)
    destino: str = Field(min_length=1, max_length=40)
    accion: str = Field(max_length=80)


class Decision(BaseModel):
    decision: str = Field(max_length=500)
    alternativa: str = Field(max_length=500)
    por_que: str = Field(max_length=1000)


class Arquitectura(BaseModel):
    titulo: str = Field(min_length=1, max_length=100)
    resumen: str = Field(min_length=1, max_length=2000)
    componentes: list[Componente] = Field(min_length=4, max_length=9)
    conexiones: list[Conexion] = Field(min_length=3, max_length=10)
    decisiones: list[Decision] = Field(min_length=2, max_length=4)
    riesgos: list[str] = Field(min_length=2, max_length=3)
    pasos: list[str] = Field(min_length=3, max_length=5)
