import uuid

from sqlalchemy import String
from sqlalchemy import Integer
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.core.database import Base


class Livro(Base):
    __tablename__ = "livros"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4
    )

    titulo: Mapped[str] = mapped_column(String(200))
    autor: Mapped[str] = mapped_column(String(150))
    isbn: Mapped[str] = mapped_column(
        String(20),
        unique=True
    )
    quantidade_total: Mapped[int] = mapped_column(
        Integer,
        default=0
    )
    quantidade_disponivel: Mapped[int] = mapped_column(
        Integer,
        default=0
    )
    status: Mapped[str] = mapped_column(
        String(20),
        default="DISPONIVEL"
    )
