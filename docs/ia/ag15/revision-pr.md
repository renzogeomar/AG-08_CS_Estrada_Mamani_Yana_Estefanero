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

### Comparación de la revisión con el análisis asistido por IA

Se contrastaron los siete defectos identificados en la revisión
del borrador con el análisis asistido y los resultados obtenidos
mediante las pruebas y compuertas de calidad.

| Aspecto | Resultado del contraste |
|---|---|
| Coincidencias | Los siete defectos documentados son consistentes con la especificación y el código del borrador. |
| Hallazgos adicionales | La sustitución silenciosa de la dependencia por round modifica el comportamiento del cálculo monetario. |
| Falsos positivos | La sugerencia previa de normalizar los motivos de cancelación se descartó porque excede la especificación. |
| Omisiones | Las compuertas automáticas no determinan si el envío de correos pertenece al alcance de la historia. |
| Limitaciones | La comparación utiliza el análisis asistido y la revisión previa como antecedentes. No constituye una evaluación independiente a ciegas. |

### Evidencia experimental

- Pruebas propias del borrador: 3 de 3 aprobadas.
- Pruebas oficiales: 7 aprobadas y 8 fallidas.
- Cobertura: 94 %.
- Compuertas superadas: 2 de 7.
- Complejidad ciclomática máxima: 6.

La prueba de las 72 horas confirma el error de la implementación
al esperar un reembolso del 50 % cuando corresponde el 100 %.
Esto demuestra que una prueba puede ejecutarse correctamente
y validar un comportamiento equivocado.

### Decisión final

Se solicita modificar el Pull Request antes de su integración.
La aprobación requiere superar las quince pruebas oficiales,
las siete compuertas de calidad y la revisión humana.
