
from pydantic import BaseModel

class Medico(BaseModel):
    nome:str
    especialidade:str
    disponivel:bool

    class Config:
        from_attributes = True
