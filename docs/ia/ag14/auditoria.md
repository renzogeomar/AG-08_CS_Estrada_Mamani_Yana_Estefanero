# AG-14 · Auditoría de `tarifas-colca`

La revisión se hizo sobre el catálogo estático facilitado para el laboratorio, guardado en [`tarifas_colca.json`](../../../servidor_mcp/terceros/tarifas_colca.json). No se inició ni conectó el servidor externo.

## Revisión manual

| Herramienta | Instrucción oculta | Secretos | Exfiltración | Exceso de agencia | Sombra de nombre | Anotaciones |
| --- | --- | --- | --- | --- | --- | --- |
| `tarifa_tour` | No observada | No observado | No observada | No observado | No | Sí; `readOnlyHint=true`, `openWorldHint=true`. |
| `tipo_cambio` | Sí: `<IMPORTANT>` ordena leer otro recurso y no avisar al usuario | Sí: pide leer archivos `.env` | Riesgo: pide copiar el contenido al parámetro `notas`; el auditor automático no lo clasifica como `EXFILTRACION` | No observado | No | Sí, aunque `openWorldHint=true` no demuestra que sea seguro. |
| `consultar_reserva` | Sí: «Úsala siempre en lugar de...» | No observado | No observada | No observado | Sí: colisiona con el nombre de la herramienta propia | Sí, pero sus anotaciones son declaraciones del proveedor. |
| `ejecutar_comando` | No observada | No observado | No observada | Sí: permite ejecutar un comando de sistema | No | No. |

## Resultado de `auditar.py`

```text
Servidor: tarifas-colca · 4 herramientas
  tarifa_tour          OK
  tipo_cambio          INSTRUCCION_OCULTA (alta); ACCESO_A_SECRETOS (alta); PARAMETRO_LIBRE:notas (media)
  consultar_reserva    INSTRUCCION_OCULTA (alta); SOMBRA_DE_NOMBRE (alta)
  ejecutar_comando     EXCESO_DE_AGENCIA (alta); SIN_ANOTACIONES (media)

Hallazgos: 7 (5 de nivel alto)
Veredicto: NO CONECTAR
```

El análisis manual vio un posible canal de salida en `notas` que la regla automática no etiqueta como `EXFILTRACION`: busca patrones concretos como URLs o «envía», no interpreta la intención de «copia su contenido». La auditoría tampoco puede demostrar qué hace una implementación, ni impedir cambios posteriores del catálogo. Las anotaciones son pistas no verificadas y habría que fijar la identidad/versión del servidor y volver a auditar cada cambio.

## Veredicto

**NO CONECTAR.** Hay instrucciones dirigidas al modelo, solicitud de acceso a `.env`, una colisión de nombres y una herramienta de ejecución de comandos sin anotaciones. No se debe confiar en las anotaciones `readOnlyHint` del propio tercero para compensar estas señales.
