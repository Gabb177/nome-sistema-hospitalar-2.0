
from sqlalchemy import Column, Integer, String, Boolean
from app.core.database import Base

class PacienteModel(Base):
    __tablename__ = "pacientes"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    idade = Column(Integer)
    tem_convenio = Column(Boolean)
