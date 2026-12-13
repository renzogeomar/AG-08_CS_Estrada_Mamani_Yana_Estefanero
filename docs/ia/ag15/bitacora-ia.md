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

## Prompts usados

Los textos siguientes fueron redactados a partir de las instrucciones del caso y adaptados a una tarea concreta por vez.

### Prompt P1 · segunda revisión

```text
Actúa como revisor senior de Python en un equipo que usa TDD. Lee la especificación HU-RC-21, el diff del Pull Request y AGENTS.md. Lista los defectos encontrados con archivo y línea, gravedad, riesgo y la compuerta que los detecta. No reescribas el código ni propongas cambios fuera del alcance de la especificación. Compara tus hallazgos con la revisión del grupo y señala aportes válidos, falsos positivos y omisiones.
```

### Especificación

```text
Lee specs/hu-rc-21/spec.md completa. Agrega los escenarios 4, 5 y 6 necesarios para cubrir los bordes exactos, las entradas inválidas y el límite del agente. Escribe pruebas ejecutables sin copiar el resultado que devuelve el código.
```

### Revisión del borrador

```text
Revisa el borrador del Pull Request contra specs/hu-rc-21/spec.md, rutacolca/politica.py y AGENTS.md. Identifica defectos de especificación, validación, dinero, límites, dependencias, efectos secundarios y pruebas. Indica línea, riesgo y compuerta; no cambies el código.
```

### AGENTS.md

```text
Actualiza AGENTS.md con reglas que hubieran evitado los defectos encontrados en el borrador. Conserva las reglas de la especificación y de las pruebas. No escribas a mano montos ni límites que ya existan en politica.py.
```

### Tarea 1 · validar entradas

```text
Primero ejecuta las pruebas. Modifica solo la validación de entradas de rutacolca/reembolso.py. Rechaza con ValueError monto fuera de rango, horas negativas, texto no numérico, NaN, infinito y motivo desconocido. Ejecuta las pruebas y la compuerta correspondiente.
```

### Tarea 2 · porcentaje

```text
Implementa el porcentaje de reembolso por anticipación a partir de la especificación. Para el cliente usa 100 % desde 72 h, 50 % desde 24 h y 0 % debajo de 24 h. Usa los bordes exactos con >= y verifica el resultado con las pruebas.
```

### Tarea 3 · monto y redondeo

```text
Calcula el monto con Decimal y ROUND_HALF_UP con dos decimales. No uses float para dinero. Ejecuta las pruebas oficiales y conserva el comportamiento definido por la especificación.
```

### Tarea 4 · derivación

```text
Deriva a supervisor cuando el reembolso supera LIMITE_AGENTE importado desde rutacolca/politica.py. No escribas el límite a mano. Usa >= solo donde corresponda y conserva la comparación estricta «supera el límite» de la especificación.
```

## Resumen

- **Correcciones al asistente:** 4 en total (marcadas arriba).
- **Tiempo invertido:** Parte A en los 25 min de clase; Parte B en una sola sesión de trabajo asistido el 12/12/2026, sin cronometrar cada tarea por separado.
- Ninguna propuesta se aceptó sin ejecutar antes las pruebas.
- Re-ejecución final (13/12/2026), tras rechazar horas infinitas: `tests/` 15/15, `tests_grupo/` 15/15, `verificar.py rutacolca.reembolso` 7/7; borrador 2/7. Salidas en `docs/ia/ag15/salidas/`.
