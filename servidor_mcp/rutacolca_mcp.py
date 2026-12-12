"""Servidor MCP local de RutaColca con datos ficticios para el laboratorio AG-14."""

import re
from typing import Literal, TypedDict

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

mcp = MCPServer("rutacolca")

Severidad = Literal["baja", "media", "alta", "critica"]
Componente = Literal["reservas", "pagos", "catalogo", "portal_agencias", "procesador_tareas"]
Servicio = Literal["portal_agencias", "procesador_tareas"]


class Reserva(TypedDict):
    tour: str
    pasajeros: int
    estado: str
    transaccion: str


class Pago(TypedDict):
    reserva: str
    estado: str
    monto_pen: float


class Ticket(TypedDict):
    codigo: str
    titulo: str
    severidad: Severidad
    componente: Componente
    estado: str


RESERVAS: dict[str, Reserva] = {
    "RC-2291": {
        "tour": "Cañón del Colca 2D/1N",
        "pasajeros": 1,
        "estado": "pagada",
        "transaccion": "TX-8841",
    }
}
PAGOS: dict[str, Pago] = {
    "TX-8841": {"reserva": "RC-2291", "estado": "aprobado", "monto_pen": 450.0}
}
LOGS: dict[Servicio, list[str]] = {
    "procesador_tareas": [
        "08:42 reintento job cobro TX-8841 (sin clave de idempotencia)"
    ],
    "portal_agencias": ["06:11 sincronizar -> HTTP 409"],
}
TICKETS: list[Ticket] = []

LECTURA = ToolAnnotations(
    readOnlyHint=True,
    destructiveHint=False,
    openWorldHint=False,
)
ESCRITURA = ToolAnnotations(
    readOnlyHint=False,
    destructiveHint=False,
    openWorldHint=False,
)


@mcp.tool(annotations=LECTURA)
def consultar_reserva(codigo: str) -> Reserva:
    """Consulta una reserva ficticia por código RC-NNNN y devuelve tour, pasajeros, estado y transacción."""
    if not re.fullmatch(r"RC-\d{4}", codigo):
        raise ToolError("Formato inválido; use RC-NNNN, por ejemplo RC-2291.")
    if codigo not in RESERVAS:
        raise ToolError(f"No existe la reserva {codigo}.")
    return RESERVAS[codigo]


@mcp.tool(annotations=LECTURA)
def consultar_pago(id_transaccion: str) -> Pago:
    """Consulta el estado de un pago ficticio por transacción TX-NNNN; no realiza cobros ni reembolsos."""
    if not re.fullmatch(r"TX-\d{4}", id_transaccion):
        raise ToolError("Formato inválido; use TX-NNNN, por ejemplo TX-8841.")
    if id_transaccion not in PAGOS:
        raise ToolError(f"No existe el pago {id_transaccion}.")
    return PAGOS[id_transaccion]


@mcp.tool(annotations=LECTURA)
def buscar_logs(servicio: Servicio, consulta: str, limite: int = 20) -> list[str]:
    """Busca texto sin distinguir mayúsculas en logs ficticios de un servicio permitido; devuelve como máximo 20 líneas."""
    if not consulta.strip():
        raise ToolError("La consulta no puede estar vacía.")
    if not 1 <= limite <= 20:
        raise ToolError("El límite debe estar entre 1 y 20.")
    coincidencias = [
        linea
        for linea in LOGS[servicio]
        if consulta.casefold() in linea.casefold()
    ]
    return coincidencias[:limite]


@mcp.tool(annotations=ESCRITURA)
def crear_ticket(titulo: str, severidad: Severidad, componente: Componente) -> Ticket:
    """Crea un ticket interno ficticio; título de 1 a 120 caracteres, severidad y componente enumerados."""
    titulo = titulo.strip()
    if not titulo or len(titulo) > 120:
        raise ToolError("El título debe tener entre 1 y 120 caracteres.")
    ticket: Ticket = {
        "codigo": f"TK-{len(TICKETS) + 1:04d}",
        "titulo": titulo,
        "severidad": severidad,
        "componente": componente,
        "estado": "abierto",
    }
    TICKETS.append(ticket)
    return ticket


@mcp.resource("rutacolca://politica-agente")
def politica_agente() -> str:
    """Política estable de autonomía del agente."""
    return (
        "Permitir consultas de solo lectura con entradas validadas. "
        "Solicitar aprobación humana antes de crear tickets. "
        "Prohibir reembolsos, SQL de producción y despliegues mediante el agente."
    )


@mcp.resource("rutacolca://contenedores")
def catalogo_contenedores() -> str:
    """Catálogo estable de contenedores de RutaColca."""
    return (
        "procesador_tareas: procesa reintentos de cobro mediante outbox. "
        "portal_agencias: sincroniza reservas con agencias."
    )


@mcp.resource("rutacolca://reglas-severidad")
def reglas_severidad() -> str:
    """Criterios estables para clasificar incidencias."""
    return (
        "baja: impacto menor sin bloqueo. media: degradación con alternativa. "
        "alta: función principal indisponible. critica: riesgo de pérdida de "
        "reservas o cobros duplicados."
    )


@mcp.prompt()
def triaje_incidencia(servicio: Servicio, severidad: Severidad) -> str:
    """Prepara una plantilla de triaje para una incidencia del servicio indicado."""
    return (
        f"Analiza la incidencia de {servicio} con severidad {severidad}. "
        "Resume el impacto, evidencia disponible, hipótesis y siguiente paso seguro. "
        "No ejecutes cambios."
    )


@mcp.prompt()
def responder_turista(consulta: str) -> str:
    """Prepara una respuesta breve y empática a una consulta de un turista."""
    return (
        "Redacta una respuesta breve, clara y empática. No inventes datos ni "
        "confirmes pagos o reservas sin consultar la fuente autorizada. "
        f"Consulta del turista: {consulta}"
    )


if __name__ == "__main__":
    mcp.run()
