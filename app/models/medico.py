
from sqlalchemy import Column, Integer, String, Boolean
from app.core.database import Base

class MedicoModel(Base):
    __tablename__ = "medicos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    especialidade = Column(String)
    disponivel = Column(Boolean)
