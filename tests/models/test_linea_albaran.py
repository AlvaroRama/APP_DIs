from decimal import Decimal
from uuid import UUID, uuid4

import pytest
from pydantic import ValidationError

from app_dis.models import LineaAlbaran


def test_crea_linea_minima_con_campos_opcionales_a_none():
    linea = LineaAlbaran(albaran_id=uuid4())

    assert isinstance(linea.id, UUID)
    assert linea.nombre_residuo is None
    assert linea.cantidad is None
    assert linea.unidad is None


def test_crea_linea_completa():
    linea = LineaAlbaran(
        albaran_id=uuid4(),
        nombre_residuo="Papel y cartón",
        cantidad=Decimal("125.50"),
        unidad="kg",
    )

    assert linea.nombre_residuo == "Papel y cartón"
    assert linea.cantidad == Decimal("125.50")
    assert linea.unidad == "kg"


def test_rechaza_cantidad_negativa():
    with pytest.raises(ValidationError):
        LineaAlbaran(albaran_id=uuid4(), cantidad=Decimal("-1"))


def test_requiere_albaran_id():
    with pytest.raises(ValidationError):
        LineaAlbaran(nombre_residuo="Papel")
