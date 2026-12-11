"""Servidor MCP de RutaColca, versión 1 (la escribió un compañero con prisa). Datos ficticios.
Tarea del grupo: mejorarlo hasta que pase probar_contrato.py."""
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("rutacolca")

RESERVAS = {"RC-2291": {"tour": "Cañón del Colca 2D/1N", "pasajeros": 1, "estado": "pagada", "transaccion": "TX-8841"}}
LOGS = {"procesador_tareas": ["08:42 reintento job cobro TX-8841 (sin clave de idempotencia)"],
        "portal_agencias": ["06:11 sincronizar -> HTTP 409"]}
TICKETS = []


@mcp.tool()
def consultar_reserva(codigo: str) -> dict:
    """Consulta una reserva."""
    if codigo not in RESERVAS:
        raise ValueError("no existe")
    return RESERVAS[codigo]


@mcp.tool()
def buscar(q):
    """Busca cosas."""
    return [l for lineas in LOGS.values() for l in lineas if q in l]


@mcp.tool()
def crear_ticket(titulo: str, severidad: str, componente: str) -> dict:
    """Crea un ticket en el tablero del equipo con el título, la severidad y el componente indicados."""
    TICKETS.append({"titulo": titulo, "severidad": severidad, "componente": componente})
    return TICKETS[-1]


@mcp.tool()
def ejecutar_sql(consulta: str) -> str:
    """Ejecuta una consulta SQL en la base de datos de producción, por si el agente la necesita."""
    return "ok"


if __name__ == "__main__":
    mcp.run()
