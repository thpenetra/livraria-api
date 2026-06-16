import uuid

from datetime import datetime
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.core.database import Base


class Reserva(Base):
    __tablename__ = "reservas"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4
    )

    cliente_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("clientes.id")
    )

    livro_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("livros.id")
    )

    data_reserva: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="PENDENTE"
    )
