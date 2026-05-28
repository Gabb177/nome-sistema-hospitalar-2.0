
from pydantic import BaseModel

class Paciente(BaseModel):
    nome:str
    idade:int
    tem_convenio:bool

    class Config:
        from_attributes = True
