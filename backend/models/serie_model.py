from pydantic import BaseModel

class Serie(BaseModel):
    nome: str
    genero: str
    nota: float