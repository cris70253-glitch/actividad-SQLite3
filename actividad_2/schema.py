from pydantic import BaseModel

class EquipoCrear(BaseModel):
    titulo: str
    lenguaje: str
    horas: str
    disponible: str

class Equiporespuesta(EquipoCrear):
    id: int

    class Config:
        from_atributes = True