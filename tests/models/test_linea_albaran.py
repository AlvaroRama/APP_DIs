from decimal import Decimal
from uuid import UUID, uuid4

import pytest
from pydantic import ValidationError

from app_dis.models import LineaAlbaran


def crear_linea(**kwargs) -> LineaAlbaran:
    datos = {
        "albaran_id": uuid4(),
        "nombre_residuo": "Residuos de construcción",
        "cantidad": Decimal("1250.50"),
        "unidad": "kg",
    }
    datos.update(kwargs)
    return LineaAlbaran(**datos)


def test_crea_linea_albaran_completa():
    linea = crear_linea()

    assert isinstance(linea.id, UUID)
    assert isinstance(linea.albaran_id, UUID)
    assert linea.nombre_residuo == "Residuos de construcción"
    assert linea.cantidad == Decimal("1250.50")
    assert isinstance(linea.cantidad, Decimal)
    assert linea.unidad == "kg"


def test_cantidad_negativa_es_rechazada():
    with pytest.raises(ValidationError):
        crear_linea(cantidad=Decimal("-1"))


def test_cantidad_cero_es_valida():
    linea = crear_linea(cantidad=Decimal("0"))

    assert linea.cantidad == Decimal("0")


def test_campos_opcionales_por_defecto():
    linea = LineaAlbaran(albaran_id=uuid4())

    assert linea.nombre_residuo is None
    assert linea.cantidad is None
    assert linea.unidad is None


def test_rechaza_albaran_id_ausente():
    with pytest.raises(ValidationError):
        LineaAlbaran(nombre_residuo="Papel y cartón")
