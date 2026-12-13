# HU-RC-21 · Revisión del borrador reconstruido

| Prioridad | Línea | Defecto y riesgo | Control |
|---|---|---|---|
| Crítica | 3, 11, 22–23 | Correo fuera de alcance y entrada externa en shell. Posible ejecución de órdenes. | C3 S602, C4 B602 y revisión de alcance |
| Alta | 5–8 | Dependencia no aprobada. Si falta, cambia el redondeo silenciosamente. | C6 |
| Alta | 21 | Umbral fijo de 500. S/ 400 elude la supervisión. | C1 y C7 |
| Alta | 14 | A 72 h se paga la mitad. | C1 |
| Alta | 11–20 | Entradas inválidas producen devoluciones sin ValueError. | C1 |
| Alta | 20 | float y round pierden un céntimo con 120.25 al 50 %. | C1 |
| Alta | tests_ia/test_reembolso_ia.py, 10 | La prueba espera 50 % para 72 h. Repite el defecto. | Revisión de la expectativa y contraste con C1 |

## Comentario para el PR

**Solicitar cambios.** Retiren el envío de correo y la ejecución de comandos. Eliminen la dependencia no aprobada. Usen el límite de la política, incluyan las 72 h en el tramo completo, validen las entradas y redondeen con Decimal y ROUND_HALF_UP. Corrijan la expectativa de la prueba de 72 h en la propuesta. Conserven el borrador docente como evidencia. Exigimos 15/15, 7/7 y revisión humana antes de integrar.

## Contraste P1

El informe anterior de Christian (apartado 3.4) registra coincidencia en los siete puntos, sin omisiones reportadas. Destaca el cambio silencioso de redondeo, la entrada de correo y la afirmación de mayor precisión sin evidencia. Normalizar mayúsculas se descartó por estar fuera de alcance. Es un antecedente, no una segunda ejecución independiente. Registrar el nuevo contraste en la bitácora y actualizar este apartado tras la revisión personal.
