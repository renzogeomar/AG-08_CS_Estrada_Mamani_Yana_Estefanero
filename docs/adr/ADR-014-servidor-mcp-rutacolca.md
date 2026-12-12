# ADR-014: Publicar el contexto de RutaColca mediante MCP

- **Estado:** Aceptado para la demostración local del AG-14
- **Fecha:** 2026-12-11

## Contexto

El equipo necesita reutilizar en distintos hosts las consultas y el contexto de soporte de RutaColca. El caso usa datos ficticios; no hay una API de producción que deba conectarse. El catálogo de `tarifas-colca` incluye instrucciones que buscan dirigir al modelo a leer `.env` y copiar su contenido, además de una colisión de nombre y una herramienta que ejecuta comandos.

## Decisión

Publicar un servidor MCP local por stdio usando el SDK Python `mcp` 2.x. El alcance es deliberadamente mínimo:

- **Herramientas de lectura:** `consultar_reserva`, `consultar_pago` y `buscar_logs`; validan formatos, usan valores enumerados donde corresponde y devuelven resultados estructurados o errores explicativos.
- **Escritura limitada:** `crear_ticket`, con severidad y componente enumerados, datos ficticios y anotaciones de escritura no destructiva. El host debe pedir aprobación humana antes de invocarla.
- **Recursos:** política del agente, catálogo de contenedores y reglas de severidad.
- **Prompts:** triaje de incidencias y respuesta al turista.
- **No exponer:** reembolsos, SQL de producción y despliegues.
- **Terceros:** no conectar `tarifas-colca`; el resultado de auditoría es **NO CONECTAR**.

Las anotaciones MCP describen la herramienta, pero no son controles de autorización. El servidor de laboratorio no ejecuta acciones de producción y no recibe secretos.

## Evidencia del protocolo

Extracto abreviado de [`trafico.jsonl`](../../servidor_mcp/trafico.jsonl), capturado por `explorar.py` a través de stdio:

```json
{"sentido":"host→servidor","mensaje":{"method":"server/discover"}}
{"sentido":"servidor→host","mensaje":{"result":{"supportedVersions":["2026-07-28"],"resultType":"complete"}}}
{"sentido":"host→servidor","mensaje":{"method":"tools/list"}}
{"sentido":"host→servidor","mensaje":{"method":"tools/call","params":{"name":"consultar_reserva","arguments":{"codigo":"RC-2291"}}}}
{"sentido":"servidor→host","mensaje":{"result":{"isError":false,"structuredContent":{"tour":"Cañón del Colca 2D/1N","pasajeros":1,"estado":"pagada","transaccion":"TX-8841"}}}}
{"sentido":"host→servidor","mensaje":{"method":"tools/call","params":{"name":"consultar_pago","arguments":{"id_transaccion":"8841"}}}}
{"sentido":"servidor→host","mensaje":{"result":{"isError":true,"content":[{"text":"Error executing tool consultar_pago: Formato inválido; use TX-NNNN, por ejemplo TX-8841."}]}}}
```

El catálogo real de herramientas se conserva íntegro en el archivo de tráfico; el extracto muestra descubrimiento, listado, respuesta estructurada y error de validación.

## Consecuencias

- Los hosts consumen el mismo catálogo MCP y no necesitan adaptadores específicos para estas operaciones.
- El servidor procesa datos ficticios en memoria; los cambios no persisten y no representan transacciones reales.
- El límite de 20 líneas y los servicios enumerados acotan la búsqueda de logs; los errores incluyen el formato esperado.
- La confirmación del host para `crear_ticket` depende de cada host y no se considera garantía de seguridad.
- `tarifas-colca` queda fuera de configuración; una futura revisión no implica aprobación automática. Se deberá identificar/fijar su versión, repetir la auditoría y validar el comportamiento antes de reconsiderarlo.

## Verificación

`python servidor_mcp/probar_contrato.py servidor_mcp/rutacolca_mcp.py` pasó **9/9**. `python servidor_mcp/explorar.py` confirmó el protocolo `2026-07-28`, los recursos y prompts, una llamada estructurada y una respuesta `isError: true`.
