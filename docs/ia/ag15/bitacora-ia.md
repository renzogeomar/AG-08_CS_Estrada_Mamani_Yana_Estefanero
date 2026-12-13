# AG-15 · Bitácora de uso de IA (E5)

Responsable: Estefanero Palma Rodrigo · Verifica: Yana Huanca Christian Alexander

- **Herramienta:** Claude (Anthropic), en claude.ai, con ejecución de código en un entorno aislado. Fecha: 12/12/2026.
- **Por qué esta herramienta:** el caso sugiere Copilot, Claude Code, Gemini CLI o Cursor. Usamos Claude porque ofrece el mismo ciclo de agente (lee los archivos del proyecto, ejecuta pytest y `calidad/verificar.py` y propone cambios tarea por tarea) y no requería instalar nada en los equipos del grupo.
- **Datos personales o credenciales en los prompts:** ninguno; solo datos ficticios del caso.
- No se usó la implementación ni el AGENTS.md de referencia de la carpeta del docente.

## Registro

| Paso | Qué pedimos | Qué aceptamos | Qué corregimos o descartamos | Quién verificó |
|---|---|---|---|---|
| Especificar | Tres escenarios de borde para HU-RC-21. | Escenarios 4, 5 y 6 con tablas de ejemplos. | Cada escenario se hizo ejecutable en `tests_grupo/`. | Sergio |
| Revisar | Revisión con el Anexo A y sondeo con casos concretos. | 7 defectos con línea, riesgo y compuerta. | El riesgo de `shell=True` se explica; no se ejecutó. | Renzo |
| P1 · segunda revisora | Revisar como revisor senior (spec + diff + AGENTS.md). | 3 aportes válidos. | **Corrección 1:** se descartó normalizar el motivo (exceso de alcance). | Renzo |
| AGENTS.md | Reglas que eviten cada defecto. | Seis pasos y nueve prohibiciones. | **Corrección 2:** se quitaron los números del límite de las reglas. | Rodrigo |
| Tarea 1 | Validar entradas. | 5 de 15 pasan. | **Corrección 3:** se agregó rechazo de texto, NaN e infinito (en monto y en horas). | Renzo |
| Tarea 2 | Porcentaje por anticipación. | 11 de 15 pasan. | Sin correcciones. | Sergio |
| Tarea 3 | Monto con `Decimal`. | 14 de 15 pasan. | Sin correcciones. | Rodrigo |
| Tarea 4 | Derivación con `LIMITE_AGENTE`. | 15 de 15 y 7 de 7. | **Corrección 4:** se pidió dejar el límite sin literal en el código. | Christian |

## Resumen

- **Correcciones al asistente:** 4 en total (marcadas arriba).
- **Tiempo invertido:** Parte A en los 25 min de clase; Parte B en una sola sesión de trabajo asistido el 12/12/2026, sin cronometrar cada tarea por separado.
- Ninguna propuesta se aceptó sin ejecutar antes las pruebas.
- Re-ejecución final (13/12/2026), tras rechazar horas infinitas: `tests/` 15/15, `tests_grupo/` 15/15, `verificar.py rutacolca.reembolso` 7/7; borrador 2/7. Salidas en `docs/ia/ag15/salidas/`.
