from decimal import Decimal

import pytest

from rutacolca.reembolso import calcular_reembolso as calcular


@pytest.mark.parametrize("horas,total", [(23.99, "0.00"), (24, "50.00"), (71.99, "50.00")])
def test_tramos(horas, total):
    resultado = calcular("100.00", horas, "cliente")
    assert resultado["monto"] == Decimal(total)
    assert resultado["requiere_supervisor"] is False


@pytest.mark.parametrize("pago,horas,motivo", [
    ("10000.01", 24, "cliente"), ("0", 24, "cliente"), ("100", -1, "clima"), ("100", 24, "lluvia")
])
def test_datos(pago, horas, motivo):
    with pytest.raises(ValueError):
        calcular(pago, horas, motivo)


@pytest.mark.parametrize("pago,total,derivar", [("600.00", "300.00", False), ("600.01", "300.01", True)])
def test_derivacion(pago, total, derivar):
    resultado = calcular(pago, 30, "cliente")
    assert resultado["monto"] == Decimal(total)
    assert resultado["requiere_supervisor"] is derivar
