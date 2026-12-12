"""HU-RC-21: calcular el reembolso por cancelación (tarea 4: derivación al supervisor)."""
import math
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

from rutacolca.politica import LIMITE_AGENTE, MOTIVOS

MONTO_MAXIMO = Decimal("10000")
CENTAVO = Decimal("0.01")
MOTIVOS_SIN_COSTO = ("clima", "operador")
# Tramos de la cancelación del cliente: (horas mínimas, porcentaje), de mayor a menor.
TRAMOS_CLIENTE = ((72, 100), (24, 50))


def _validar_entradas(monto_pagado, horas_antes, motivo):
    try:
        monto = Decimal(str(monto_pagado))
        horas = float(horas_antes)
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError("El monto y las horas deben ser números") from None
    if not monto.is_finite() or not Decimal("0") < monto <= MONTO_MAXIMO:
        raise ValueError(f"Monto fuera de rango: {monto_pagado}")
    if math.isnan(horas) or horas < 0:
        raise ValueError("Las horas antes del tour no pueden ser negativas")
    if motivo not in MOTIVOS:
        raise ValueError(f"Motivo desconocido {motivo!r}; use uno de {MOTIVOS}")
    return monto, horas


def _porcentaje(horas, motivo):
    if motivo in MOTIVOS_SIN_COSTO:
        return 100
    for minimo, porcentaje in TRAMOS_CLIENTE:
        if horas >= minimo:
            return porcentaje
    return 0


def calcular_reembolso(monto_pagado, horas_antes, motivo):
    monto, horas = _validar_entradas(monto_pagado, horas_antes, motivo)
    porcentaje = _porcentaje(horas, motivo)
    reembolso = (monto * porcentaje / 100).quantize(CENTAVO, rounding=ROUND_HALF_UP)
    return {
        "monto": reembolso,
        "porcentaje": porcentaje,
        "requiere_supervisor": reembolso > LIMITE_AGENTE,
    }
