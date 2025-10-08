from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="UserAuthAPI",
    description="API de prueba para listar usuarios en memoria.",
    version="1.0.0",
    contact={
        "name": "Pedro Millán",
        "url": "https://www.linkedin.com/in/pedro-pablo-millán-mompó-499a36377/",
        "email": "millanpedrop@gmail.com",
    },
)
# Modelo de usuario (para validación y documentación):
class User(BaseModel):
    id: int
    username: str

# Endpoint raíz:
@app.get("/")
def root():
    return {"status": "O.K.", "message": "UserAuthAPI funcionando correctamente"}

# Endpoint de ejemplo:
@app.get("/usuarios", response_model=list[User]) #--> Validamos formato de respuesta
def listar_usuarios():
    return [
        {"id": 1, "username": "ana"},
        {"id": 2, "username": "bruno"},
    ]

# Endpoint "health check":
@app.get("/health")
def health_check():
    return {"status": "corriendo", "uptime": "OK"}

