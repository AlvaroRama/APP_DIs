from datetime import date
from uuid import UUID, uuid4

import pytest
from pydantic import ValidationError

from app_dis.models import Albaran


def test_crea_albaran_minimo_con_campos_opcionales_a_none():
    albaran = Albaran(
        archivo_original_id=uuid4(),
        datos_extraidos_id=uuid4(),
        gestor="magonsa",
    )

    assert isinstance(albaran.id, UUID)
    assert albaran.numero_albaran is None
    assert albaran.documento_identificacion is None
    assert albaran.fecha_envio is None
    assert albaran.nombre_productor is None
    assert albaran.nima_productor is None


def test_crea_albaran_completo():
    albaran = Albaran(
        archivo_original_id=uuid4(),
        datos_extraidos_id=uuid4(),
        gestor="magonsa",
        numero_albaran="A-001",
        documento_identificacion="B12345678",
        fecha_envio=date(2026, 1, 15),
        nombre_productor="Empresa S.L.",
        nima_productor="123456",
    )

    assert albaran.numero_albaran == "A-001"
    assert albaran.fecha_envio == date(2026, 1, 15)


def test_requiere_identificadores_y_gestor():
    with pytest.raises(ValidationError):
        Albaran(gestor="magonsa")
