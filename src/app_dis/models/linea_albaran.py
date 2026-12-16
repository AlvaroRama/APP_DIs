from decimal import Decimal
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class LineaAlbaran(BaseModel):
    id: UUID = Field(default_factory=uuid4)

    albaran_id: UUID

    nombre_residuo: str | None = None

    cantidad: Decimal | None = Field(default=None, ge=0)
    unidad: str | None = None