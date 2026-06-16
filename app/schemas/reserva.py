from datetime import datetime
from uuid import UUID

from pydantic import BaseModel
from pydantic import field_validator


class ReservaCreate(BaseModel):
    cliente_id: UUID
    livro_id: UUID

    @field_validator('cliente_id')
    @classmethod
    def validar_cliente(cls, value):
        if value is None:
            raise ValueError('cliente obrigatório')
        return value


class ReservaRead(BaseModel):
    id: UUID
    cliente_id: UUID
    livro_id: UUID
    data_reserva: datetime
    status: str

    model_config = {'from_attributes': True}
