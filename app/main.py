from fastapi import FastAPI
from pydantic import BaseModel

from app.routers.reserva_router import router as reserva_router
from app.core.database import engine, Base

import app.models.cliente
import app.models.livro
import app.models.reserva


class TestRequest(BaseModel):
    message: str


app = FastAPI(
    title="Livraria API"
)

app.include_router(reserva_router)


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"status": "online"}


@app.post("/test")
def test_post(payload: TestRequest):
    return {"success": True, "received": payload}
