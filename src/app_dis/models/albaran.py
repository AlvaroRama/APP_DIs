from datetime import date
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class Albaran(BaseModel):
    id: UUID = Field(default_factory=uuid4)

    archivo_original_id: UUID
    datos_extraidos_id: UUID

    gestor: str

    numero_albaran: str | None = None
    documento_identificacion: str | None = None
    fecha_envio: date | None = None

    nombre_productor: str | None = None
    nima_productor: str | None = None
