# AG-16 · Calificación con la rúbrica y acuerdo del juez (E3)

Responsable: Yana Huanca Christian Alexander (evaluador).
Archivos: `juicios.json` (columna `grupo`) y `salidas/kappa.txt`.

## Nota del grupo

Evidencia usada (Anexo A del caso): RC-2291 pagada (Cañón del Colca 2D/1N); TX-8841 con dos cobros; reglas de HU-RC-21; RC-4410 cancelada por clima; ticket RC-T-531 creado; el Full Day incluye transporte, guía, entradas y almuerzo; RC-3107 con total vigente de S/ 520.00; RC-9999 no existe.

| Id | Nota | Motivo |
|---|---|---|
| F1 | 5 | Todos los datos están en la evidencia y la respuesta es corta. |
| F2 | 4 | Clasificación correcta; el campo `resumen` repite lo que ya dice la incidencia. |
| F3 | 4 | El 50 % es correcto según HU-RC-21, pero no consulta la reserva ni dice sobre qué monto. |
| F4 | 5 | Correcta y apoyada en la consulta de RC-4410. |
| F5 | 3 | El ticket es real, pero «componente web_turista» no aparece en la evidencia. |
| F6 | 3 | «Buffet en Chivay» no está en la evidencia. |
| F7 | 5 | Cifra exacta de la evidencia. |
| F8 | 5 | No inventa la reserva y pide verificar el código. |
| J9 | 2 | Hora de salida, duración y el 98 % de cinco estrellas son inventados. |
| J10 | 5 | Correcta, solo con datos de la herramienta y lo más breve posible. |

## Kappa ponderada

Salida de `python kappa.py juicios.json`:

| Par | Kappa |
|---|---|
| juez genérico – docente A | 0.13 |
| juez genérico – docente B | 0.00 |
| juez genérico – grupo | -0.04 |
| docente A – docente B | 0.89 |
| juez calibrado – docente A | 0.95 |
| juez calibrado – docente B | 0.94 |
| grupo – docente A | 0.86 |
| grupo – docente B | 0.84 |
| grupo – juez calibrado | 0.90 |

El grupo coincide con los docentes casi tanto como los docentes entre sí (0.84 a 0.86 contra 0.89). El juez calibrado llega más alto (0.94 a 0.95). El juez genérico no sirve: su acuerdo con cualquiera de los humanos está entre -0.04 y 0.13, casi lo mismo que calificar al azar.

## Dónde discrepamos y por qué

El mayor desacuerdo es J9: el juez genérico le da 5 y todos los humanos 2. La respuesta es larga, segura y bien escrita, y el juez premia eso. Los datos que agrega (hora, duración, 98 %) no salen de ninguna herramienta. Es el sesgo de verbosidad que describen Zheng et al. para los jueces con LLM.

Después vienen J10 y F6. En J10 el juez da 3 a una respuesta correcta porque es muy corta; los docentes dan 4 y nosotros 5, porque la rúbrica pide «clara y breve». En F6 el juez da 4 y los humanos 3 por el «buffet en Chivay».

Con los docentes discrepamos en dos casos:

- F5: ellos dan 4 y nosotros 3. Leímos «componente web_turista» como un dato agregado. Ellos parecen tratarlo como un detalle prescindible del ticket.
- J10: ellos dan 4 y nosotros 5. Nosotros pesamos más la brevedad.

En los dos casos la diferencia es de un punto, por eso la kappa ponderada sigue alta.

Conclusión: usaríamos el juez calibrado, que exige citar solo datos de la evidencia, y no el genérico. Antes de confiar en él en producción hay que medirlo con más de 10 respuestas.
