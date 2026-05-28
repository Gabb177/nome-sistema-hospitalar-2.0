
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.paciente import Paciente
from app.models.paciente import PacienteModel
from app.core.database import SessionLocal

router = APIRouter(
    prefix="/pacientes",
    tags=["Pacientes"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def listar(db: Session = Depends(get_db)):
    return db.query(PacienteModel).all()

@router.post("/")
def criar(paciente: Paciente, db: Session = Depends(get_db)):

    novo_paciente = PacienteModel(
        nome=paciente.nome,
        idade=paciente.idade,
        tem_convenio=paciente.tem_convenio
    )

    db.add(novo_paciente)
    db.commit()
    db.refresh(novo_paciente)

    return novo_paciente

@router.put("/{id}")
def atualizar(id:int, paciente:Paciente, db: Session = Depends(get_db)):

    paciente_db = db.query(PacienteModel).filter(PacienteModel.id == id).first()

    if not paciente_db:
        return {"erro":"Paciente não encontrado"}

    paciente_db.nome = paciente.nome
    paciente_db.idade = paciente.idade
    paciente_db.tem_convenio = paciente.tem_convenio

    db.commit()

    return {"mensagem":"Paciente atualizado"}

@router.delete("/{id}")
def deletar(id:int, db: Session = Depends(get_db)):

    paciente_db = db.query(PacienteModel).filter(PacienteModel.id == id).first()

    if not paciente_db:
        return {"erro":"Paciente não encontrado"}

    db.delete(paciente_db)
    db.commit()

    return {"mensagem":"Paciente deletado"}
