
from datetime import datetime, timezone
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class ArchivoOriginal(BaseModel):
    id: UUID = Field(default_factory=uuid4)

    gestor: str

    nombre_fichero: str
    ruta: str

    hash_sha256: str = Field(pattern=r"^[a-fA-F0-9]{64}$")
    tamano_bytes: int = Field(ge=0)

    recibido_en: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )