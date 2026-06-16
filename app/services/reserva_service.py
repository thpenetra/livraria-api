from sqlalchemy.orm import Session

from app.models.livro import Livro
from app.models.reserva import Reserva


class ReservaService:

    @staticmethod
    def criar(db: Session, reserva: Reserva):
        livro = db.get(Livro, reserva.livro_id)

        if livro is None:
            raise ValueError('Livro não encontrado')

        if livro.quantidade_disponivel <= 0:
            raise ValueError('Livro sem estoque disponível')

        livro.quantidade_disponivel -= 1

        db.add(reserva)
        db.commit()
        db.refresh(reserva)

        return reserva
