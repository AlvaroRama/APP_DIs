from datetime import datetime
from uuid import UUID

import pytest
from pydantic import ValidationError

from app_dis.models import ArchivoOriginal


def crear_archivo(**kwargs) -> ArchivoOriginal:
    datos = {
        "gestor": "magonsa",
        "nombre_fichero": "albaran.pdf",
        "ruta": "/datos/magonsa/albaran.pdf",
        "hash_sha256": "a" * 64,
        "tamano_bytes": 1024,
    }
    datos.update(kwargs)
    return ArchivoOriginal(**datos)


def test_crea_archivo_con_valores_por_defecto():
    archivo = crear_archivo()

    assert isinstance(archivo.id, UUID)
    assert isinstance(archivo.recibido_en, datetime)
    assert archivo.recibido_en.tzinfo is not None


def test_rechaza_hash_invalido():
    with pytest.raises(ValidationError):
        crear_archivo(hash_sha256="no-es-un-hash")


def test_rechaza_tamano_negativo():
    with pytest.raises(ValidationError):
        crear_archivo(tamano_bytes=-1)


def test_rechaza_gestor_vacio():
    with pytest.raises(ValidationError):
        crear_archivo(gestor=None)
