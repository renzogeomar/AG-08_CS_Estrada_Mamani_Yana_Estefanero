# AG-15 · Bitácora de uso de IA

- **Herramienta:** Claude (Anthropic), en claude.ai, con ejecución de código en un entorno aislado. 12/12/2026.
- **Datos personales o credenciales en los prompts:** ninguno. Solo se usaron los datos ficticios del caso.
- **Material docente:** se usó el material del alumno (`alumno/`). No se copió la implementación ni el AGENTS.md de referencia de la carpeta `docente/`.

| Paso | Prompt (resumen) | Qué aceptamos | Qué corregimos o descartamos | Quién verificó |
| --- | --- | --- | --- | --- |
| Parte A · Especificar | Completar HU-RC-21 con tres escenarios de borde. | Escenarios 4 (24 h, 23.9 h, 71.9 h), 5 (entradas inválidas) y 6 (límite de S/ 300). | Cada escenario se hizo ejecutable en `tests_grupo/`. | Sergio |
| Parte A · Revisar | Revisar el PR con el Anexo A y sondear el borrador con casos concretos. | Los 7 defectos con línea, riesgo y compuerta; sondeo con 10 casos reales. | No se ejecutó nada peligroso: el riesgo de `shell=True` se explica, no se prueba. | Renzo |
| Parte A · P1 | Actuar como revisor senior de Python (spec + diff + AGENTS.md). | 3 observaciones extra válidas (ver informe 3.4). | Se descartó por exceso de alcance la sugerencia de normalizar mayúsculas del motivo. | Renzo |
| Parte B · AGENTS.md | Redactar reglas que habrían evitado cada defecto. | 9 reglas en «Prohibido» y 6 en «Cómo trabajar». | Se quitaron los números 300 y 500 de las reglas: la compuerta 7 los busca como texto. | Rodrigo |
| Parte B · TDD tarea 1 | Validar entradas. | `_validar_entradas`: 5 de 15 pruebas pasan. | Se agregó rechazo de texto no numérico, NaN e infinito. | Renzo |
| Parte B · TDD tarea 2 | Porcentaje por anticipación. | Tramos en una tabla `TRAMOS_CLIENTE`: 11 de 15. | — | Sergio |
| Parte B · TDD tarea 3 | Monto con `Decimal`. | `ROUND_HALF_UP` a dos decimales: 14 de 15. | — | Rodrigo |
| Parte B · TDD tarea 4 | Derivar con `LIMITE_AGENTE`. | 15 de 15; 7/7 compuertas. | El código no contiene el literal 300. | Christian |

Etapas rojo → verde registradas: 0/15 → 5/15 → 11/15 → 14/15 → 15/15 (`salidas/05_tdd_etapas.txt`).

**Tiempo y correcciones.** El trabajo asistido se hizo en una sola sesión; no se cronometró por tarea. Ninguna propuesta se aceptó sin ejecutar las pruebas.
**Regla del grupo:** nada se fusiona si alguien del equipo no puede explicarlo; cada integrante debe poder explicar la tarea que verificó.
