"""HU-RC-21: calcular el reembolso por cancelación (tarea 1: validar entradas)."""
import math
from decimal import Decimal, InvalidOperation

from rutacolca.politica import MOTIVOS

MONTO_MAXIMO = Decimal("10000")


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


def calcular_reembolso(monto_pagado, horas_antes, motivo):
    _validar_entradas(monto_pagado, horas_antes, motivo)
    raise NotImplementedError
