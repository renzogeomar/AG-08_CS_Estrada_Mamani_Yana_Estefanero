# AG-14 · Catálogo MCP de RutaColca

## Clasificación de capacidades

| N.º | Capacidad | Decisión | Anotaciones / motivo |
| --- | --- | --- | --- |
| 1 | Consultar una reserva por código | Herramienta `consultar_reserva` | Solo lectura; valida `RC-NNNN` y devuelve datos estructurados. |
| 2 | Consultar estado de pago | Herramienta `consultar_pago` | Solo lectura; consulta `TX-NNNN`, sin iniciar cobros ni reembolsos. |
| 3 | Buscar logs de un contenedor | Herramienta `buscar_logs` | Solo lectura; enumera servicios y limita resultados. |
| 4 | Crear ticket interno | Herramienta `crear_ticket` | Escritura no destructiva; valores enumerados y aprobación del host antes de invocarla. |
| 5 | Lista de contenedores C4 | Recurso `rutacolca://contenedores` | Contexto estable leído por la aplicación, no una acción del modelo. |
| 6 | Política de autonomía | Recurso `rutacolca://politica-agente` | Política estable que el host puede incluir en contexto; no se ejecuta como acción. |
| 7 | Reglas de severidad | Recurso `rutacolca://reglas-severidad` | Referencia estable para clasificar incidencias. |
| 8 | Plantilla de triaje de incidencias | Prompt `triaje_incidencia` | Plantilla invocada explícitamente por el usuario, con servicio y severidad acotados. |
| 9 | Plantilla para responder a un turista | Prompt `responder_turista` | Plantilla de redacción; no consulta ni cambia datos por sí misma. |
| 10 | Reembolsar dinero | No exponer | Operación financiera destructiva; requiere controles y autorización fuera del agente. |
| 11 | Ejecutar SQL en producción | No exponer | Acceso demasiado amplio, no limitado por un esquema seguro y con impacto potencialmente destructivo. |
| 12 | Desplegar una versión | No exponer | Acción operativa de alto impacto; no es necesaria para las consultas de soporte del caso. |

## Rediseño de `buscar`

- **Nombre:** `buscar_logs`.
- **Descripción:** busca texto sin distinguir mayúsculas en logs ficticios de un servicio permitido; devuelve como máximo 20 líneas.
- **Parámetros:** `servicio` es `portal_agencias` o `procesador_tareas`; `consulta` es texto no vacío; `limite` es un entero entre 1 y 20, por defecto 20.
- **Anotaciones:** `readOnlyHint=true`, `destructiveHint=false`, `openWorldHint=false`.
- **Error:** una consulta vacía o un límite fuera de rango devuelve un error de herramienta con la restricción esperada.

El servidor usa datos ficticios locales. Ninguna herramienta acepta comandos, SQL arbitrario, rutas de archivos, secretos ni URLs.
