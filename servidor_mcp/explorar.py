"""Se conecta al servidor como lo haría un host (stdio, a través del espía) y lo explora."""
import asyncio, sys, pathlib
from mcp import Client
from mcp.client.stdio import StdioServerParameters

AQUI = pathlib.Path(__file__).parent


async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(AQUI / "espia.py"), str(AQUI / "rutacolca_mcp.py")])
    async with Client(params) as c:
        print("Protocolo:", c.protocol_version)
        for t in (await c.list_tools()).tools:
            print(f"herramienta {t.name:<18} solo_lectura={t.annotations.read_only_hint}")
        for r in (await c.list_resources()).resources:
            print("recurso    ", r.uri)
        for p in (await c.list_prompts()).prompts:
            print("prompt     ", p.name)
        r = await c.call_tool("consultar_reserva", {"codigo": "RC-2291"})
        print("consultar_reserva ->", r.structured_content)
        r = await c.call_tool("consultar_pago", {"id_transaccion": "8841"})
        print("error ->", r.is_error, r.content[0].text)

asyncio.run(main())
