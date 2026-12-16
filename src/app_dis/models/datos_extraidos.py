from datetime import datetime, timezone
from typing import Any
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class DatosExtraidos(BaseModel):
    id: UUID = Field(default_factory=uuid4)

    archivo_original_id: UUID

    datos: dict[str, Any]
    texto_extraido: str | None = None

    extraido_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )