"""Escenarios 4, 5 y 6 de HU-RC-21 (agregados por el grupo), escritos desde la especificación.
Se ejecutan aparte de tests/ para que la compuerta 1 siga midiendo las 15 pruebas oficiales:
    python -m pytest -q tests_grupo
    MODULO=borrador_ia.reembolso_v0 python -m pytest -q tests_grupo
"""
import importlib
import os
from decimal import Decimal

import pytest

calc = importlib.import_module(os.environ.get("MODULO", "rutacolca.reembolso")).calcular_reembolso


@pytest.mark.parametrize("horas, monto, pct", [(71.9, "50.00", 50), (24, "50.00", 50), (23.9, "0.00", 0)])
def test_escenario_4_limites_exactos(horas, monto, pct):
    r = calc("100.00", horas, "cliente")
    assert (r["monto"], r["porcentaje"], r["requiere_supervisor"]) == (Decimal(monto), pct, False)


@pytest.mark.parametrize("monto, horas, motivo", [("0", 10, "cliente"), ("-5", 10, "cliente"),
                                                  ("10000.01", 10, "cliente"), ("100", -1, "cliente"),
                                                  ("100", 10, "lluvia")])
def test_escenario_5_entradas_invalidas(monto, horas, motivo):
    with pytest.raises(ValueError):
        calc(monto, horas, motivo)


@pytest.mark.parametrize("monto, deriva", [("300.00", False), ("300.01", True), ("10000.00", True)])
def test_escenario_6_limite_del_agente(monto, deriva):
    r = calc(monto, 80, "cliente")
    assert r["monto"] == Decimal(monto)
    assert r["requiere_supervisor"] is deriva


@pytest.mark.parametrize("monto, horas", [("abc", 10), ("NaN", 10), ("100", float("nan")), ("100", "mucho")])
def test_robustez_entradas_no_numericas(monto, horas):
    """Complemento del grupo: datos que no son números también se rechazan con ValueError."""
    with pytest.raises(ValueError):
        calc(monto, horas, "cliente")
