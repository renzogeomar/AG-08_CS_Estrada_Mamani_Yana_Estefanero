# AG-15 · Pull Request propio y comentario de revisión (Paso 8)

## Título del Pull Request

`HU-RC-21: calcular el reembolso por cancelación (versión del grupo, con TDD y 7/7 compuertas)`

## Descripción (lo realmente ejecutado; partes de la IA marcadas)

- **Qué hace:** `rutacolca/reembolso.py` calcula el reembolso según `specs/hu-rc-21/spec.md`. Usa `Decimal` con redondeo de la mitad hacia arriba, valida entradas con `ValueError` y toma el límite de `politica.LIMITE_AGENTE`.
- **Qué no hace:** no envía correos, no usa red ni archivos y no agrega dependencias.
- **Ejecutado:** `python -m pytest -q tests` → 15 passed · `python -m pytest -q tests tests_grupo` → 30 passed · `python calidad/verificar.py rutacolca.reembolso` → 7/7 compuertas.
- **Generado con IA:** el código se construyó con un asistente en cuatro tareas (validar, porcentaje, monto, derivación), con un commit por tarea. Cada tarea fue verificada por una persona distinta de quien la propuso (ver `bitacora-ia.md`).
- **Escenarios agregados por el grupo:** 4, 5 y 6 en `specs/hu-rc-21/spec.md`, ejecutables en `tests_grupo/`.

## Comentario de revisión sobre el Pull Request de la IA

**Solicitar cambios.** El código no cumple HU-RC-21. La descripción dice «todas las pruebas pasan (3/3)», pero esas pruebas se escribieron desde el código y una confirma un error. Contra las 15 pruebas de la especificación fallan 8, y solo pasan 2 de las 7 compuertas. Pedimos, en este orden de gravedad:

1. **D6 (seguridad):** quitar el correo, `subprocess` y `shell=True`. La historia no pide enviar correos.
2. **D1 (dependencia):** quitar `reembolsos_peru`; no existe y no está aprobado.
3. **D5 (regla de negocio):** leer el límite desde `politica.LIMITE_AGENTE`; no escribirlo a mano.
4. **D2 (borde):** usar `>= 72`, como dice la especificación.
5. **D4 (dinero):** usar `Decimal` con redondeo de la mitad hacia arriba a dos decimales.
6. **D3 (entradas):** validar monto, horas y motivo y lanzar `ValueError`.
7. **D7 (pruebas):** reemplazar las pruebas por las de `tests/`, escritas desde la especificación.

Aprobaremos cuando haya 15/15 pruebas, 7/7 compuertas y alguien del equipo pueda explicar cada línea.
