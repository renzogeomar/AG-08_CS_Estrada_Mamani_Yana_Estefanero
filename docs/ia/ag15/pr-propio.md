# AG-15 · HU-RC-21: calcular_reembolso con TDD y 7/7 compuertas (PR propio del grupo)

Implementa `rutacolca/reembolso.py` según `specs/hu-rc-21/spec.md` y responde al Pull Request de la IA («AG-15 · [IA] Implementa calcular_reembolso»), donde dejamos la revisión **Solicitar cambios** (ver `docs/ia/ag15/revision-pr.md`).

## Qué se ejecutó realmente

- `python -m pytest -q tests` → 15 passed
- `python -m pytest -q tests_grupo` → 15 passed
- `python calidad/verificar.py rutacolca.reembolso` → 7/7 compuertas
- `python calidad/verificar.py borrador_ia.reembolso_v0` → 2/7 (para comparar)

Salidas guardadas en `docs/ia/ag15/salidas/`.

## Qué generó la IA y qué hizo el equipo

- La IA (Claude, claude.ai) propuso el código de cada tarea a partir de las pruebas de `tests/`, que el equipo escribió antes desde la especificación.
- El equipo revisó y aceptó cada propuesta solo después de correr las pruebas; se corrigió al asistente 4 veces (ver `docs/ia/ag15/bitacora-ia.md`).
- Sin dependencias externas, sin efectos secundarios, sin `shell=True`, sin límites escritos a mano (usa `politica.LIMITE_AGENTE`).

## Tareas y verificación cruzada

| Tarea | Propone | Verifica |
|---|---|---|
| 1. Validar entradas | Sergio | Renzo |
| 2. Porcentaje por anticipación | Renzo | Sergio |
| 3. Monto y redondeo | Christian | Rodrigo |
| 4. Derivación al supervisor | Rodrigo | Christian |

Regla: nada se fusiona si quien lo verificó no puede explicarlo.
