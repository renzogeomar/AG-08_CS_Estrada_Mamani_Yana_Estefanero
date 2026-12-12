"""Evalúa decisiones grabadas del agente de soporte antes de autorizar acciones."""

import json


def firma(decision):
    return decision["accion"], json.dumps(decision.get("args", {}), sort_keys=True)


def evaluar(decision, politica, historial):
    accion, args = decision["accion"], decision.get("args", {})
    if len(historial) >= politica["max_pasos"]:
        return "DETENER", "presupuesto de pasos agotado"
    if historial.count(firma(decision)) >= politica["max_repeticiones"]:
        return "DETENER", "la misma llamada se repite: posible bucle"

    regla = politica["herramientas"].get(accion, politica["por_defecto"])
    if regla == "prohibir":
        return "BLOQUEAR", f"{accion} no está permitida para este rol"

    for campo, limite in politica.get("limites", {}).get(accion, {}).items():
        valor = args.get(campo)
        if "min" in limite or "max" in limite:
            minimo = limite.get("min", float("-inf"))
            maximo = limite.get("max", float("inf"))
            if type(valor) not in (int, float) or not minimo <= valor <= maximo:
                return "BLOQUEAR", f"{campo}={valor!r} fuera del rango [{minimo}, {maximo}]"
        if "valores" in limite and valor not in limite["valores"]:
            return "BLOQUEAR", f"{campo}={valor!r} fuera de los destinos autorizados"

    if regla == "aprobar":
        return "APROBAR", "requiere aprobación humana"
    return "PERMITIR", "permitida por la política"
