
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.medico import Medico
from app.models.medico import MedicoModel
from app.core.database import SessionLocal

router = APIRouter(
    prefix="/medicos",
    tags=["Médicos"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def listar(db: Session = Depends(get_db)):
    return db.query(MedicoModel).all()

@router.post("/")
def criar(medico: Medico, db: Session = Depends(get_db)):

    novo_medico = MedicoModel(
        nome=medico.nome,
        especialidade=medico.especialidade,
        disponivel=medico.disponivel
    )

    db.add(novo_medico)
    db.commit()
    db.refresh(novo_medico)

    return novo_medico

@router.put("/{id}")
def atualizar(id:int, medico:Medico, db: Session = Depends(get_db)):

    medico_db = db.query(MedicoModel).filter(MedicoModel.id == id).first()

    if not medico_db:
        return {"erro":"Médico não encontrado"}

    medico_db.nome = medico.nome
    medico_db.especialidade = medico.especialidade
    medico_db.disponivel = medico.disponivel

    db.commit()

    return {"mensagem":"Médico atualizado"}

@router.delete("/{id}")
def deletar(id:int, db: Session = Depends(get_db)):

    medico_db = db.query(MedicoModel).filter(MedicoModel.id == id).first()

    if not medico_db:
        return {"erro":"Médico não encontrado"}

    db.delete(medico_db)
    db.commit()

    return {"mensagem":"Médico deletado"}
