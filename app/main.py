
from fastapi import FastAPI
from app.routers import pacientes, medicos

app = FastAPI(title="Sistema Hospitalar")

@app.get("/")
def home():
    return {"mensagem":"API funcionando"}

app.include_router(pacientes.router)
app.include_router(medicos.router)
