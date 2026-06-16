from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.reserva import Reserva
from app.schemas.reserva import ReservaCreate, ReservaRead
from app.services.reserva_service import ReservaService

router = APIRouter(
    prefix='/reservas',
    tags=['Reservas'],
)


@router.get('/', response_model=list[ReservaRead])
def listar(
    limit: int = 10,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    return db.query(Reserva).limit(limit).offset(offset).all()


@router.post('/', response_model=ReservaRead)
def criar(reserva_in: ReservaCreate, db: Session = Depends(get_db)):
    reserva = Reserva(
        cliente_id=reserva_in.cliente_id,
        livro_id=reserva_in.livro_id,
    )
    try:
        reserva = ReservaService.criar(db, reserva)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return reserva
