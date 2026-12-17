from datetime import date
from uuid import UUID, uuid4

import pytest
from pydantic import ValidationError

from app_dis.models import Albaran


def crear_albaran(**kwargs) -> Albaran:
    datos = {
        "archivo_original_id": uuid4(),
        "datos_extraidos_id": uuid4(),
        "gestor": "carpa",
        "numero_albaran": "A-001",
        "documento_identificacion": "B12345678",
        "fecha_envio": date(2026, 12, 15),
        "nombre_productor": "Empresa de prueba",
        "nima_productor": "2800000000",
    }
    datos.update(kwargs)
    return Albaran(**datos)


def test_crea_albaran_completo():
    albaran = crear_albaran()

    assert isinstance(albaran.id, UUID)
    assert isinstance(albaran.archivo_original_id, UUID)
    assert isinstance(albaran.datos_extraidos_id, UUID)
    assert albaran.gestor == "carpa"
    assert albaran.numero_albaran == "A-001"
    assert albaran.documento_identificacion == "B12345678"
    assert albaran.fecha_envio == date(2026, 12, 15)
    assert albaran.nombre_productor == "Empresa de prueba"
    assert albaran.nima_productor == "2800000000"


def test_campos_opcionales_por_defecto():
    albaran = Albaran(
        archivo_original_id=uuid4(),
        datos_extraidos_id=uuid4(),
        gestor="carpa",
    )

    assert albaran.numero_albaran is None
    assert albaran.documento_identificacion is None
    assert albaran.fecha_envio is None
    assert albaran.nombre_productor is None
    assert albaran.nima_productor is None


@pytest.mark.parametrize(
    "campo", ["archivo_original_id", "datos_extraidos_id", "gestor"]
)
def test_rechaza_campo_obligatorio_ausente(campo):
    datos = {
        "archivo_original_id": uuid4(),
        "datos_extraidos_id": uuid4(),
        "gestor": "carpa",
    }
    datos.pop(campo)

    with pytest.raises(ValidationError):
        Albaran(**datos)
