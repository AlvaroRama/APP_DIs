from datetime import datetime
from uuid import UUID, uuid4

import pytest
from pydantic import ValidationError

from app_dis.models import DatosExtraidos


def test_crea_datos_extraidos_con_valores_por_defecto():
    datos = DatosExtraidos(archivo_original_id=uuid4(), datos={"numero": "123"})

    assert isinstance(datos.id, UUID)
    assert datos.texto_extraido is None
    assert isinstance(datos.extraido_en, datetime)
    assert datos.extraido_en.tzinfo is not None


def test_conserva_datos_originales():
    originales = {"numero": "123", "lineas": [{"residuo": "Papel"}]}
    datos = DatosExtraidos(archivo_original_id=uuid4(), datos=originales)

    assert datos.datos == originales


def test_requiere_archivo_original_id():
    with pytest.raises(ValidationError):
        DatosExtraidos.model_validate({"datos": {}})