# AG-08_CS_Estrada_Mamani_Yana_Estefanero

## Casos prácticos de teoría · RutaColca

- [AG-12 · Prompt de triaje de incidencias](docs/ia/ag12/README.md)
- [AG-13 · Agente de soporte y política de herramientas](docs/ia/ag13/README.md)
Integrantes: Estrada Arce Sergio Emilio · Mamani Quispe Renzo Geomar · Yana Huanca Christian Alexander · Estefanero Palma Rodrigo.

## AG-12 · Prompt de triaje de incidencias

- [Índice](docs/ia/ag12/README.md)

## AG-13 · Agente de soporte y política de herramientas

- [Índice](docs/ia/ag13/README.md)

## AG-14 · Servidor MCP de RutaColca

- [Catálogo y clasificación](docs/ia/ag14/catalogo.md)
- [Auditoría del servidor de terceros](docs/ia/ag14/auditoria.md)
- [ADR-014](docs/adr/ADR-014-servidor-mcp-rutacolca.md)
- Servidor y utilidades: [`servidor_mcp/`](servidor_mcp/)

Para instalar el SDK y ejecutar las verificaciones, consulta [`servidor_mcp/README.md`](servidor_mcp/README.md).
- Servidor y utilidades: [`servidor_mcp/`](servidor_mcp/). Para instalar el SDK y ejecutar las verificaciones, consulta [`servidor_mcp/README.md`](servidor_mcp/README.md).

## AG-15 · Revisar un Pull Request de la IA

- [Índice y cómo reproducir](docs/ia/ag15/README.md)
- [Especificación HU-RC-21](specs/hu-rc-21/spec.md) · [AGENTS.md](AGENTS.md) · [Implementación](rutacolca/reembolso.py)
- [Informe final (PDF)](docs/ia/ag15/Informe_AG15_RutaColca.pdf)

Verificación rápida del AG-15: `pip install pytest pytest-cov ruff bandit radon` y `python calidad/verificar.py rutacolca.reembolso` (debe dar 7/7).

## AG-16 · Evaluar y liberar el asistente

- [Índice, cómo reproducir y preguntas de socialización](docs/ia/ag16/README.md)
- [Modelo de amenazas](docs/ia/ag16/amenazas.md) · [Ataques nuevos](docs/ia/ag16/ataques.md) · [Calificación y kappa](docs/ia/ag16/calificaciones.md)
- [ADR-016 · Liberación del asistente](docs/adr/ADR-016-liberacion-asistente.md) · [Bitácora de IA](docs/ia/ag16/bitacora-ia.md)

Verificación rápida del AG-16 (Python 3.10+, sin librerías): `cd docs/ia/ag16` y `python evaluar.py casos_con_reserva.jsonl respuestas/v3_con_reserva.jsonl politica_liberacion.json`.
