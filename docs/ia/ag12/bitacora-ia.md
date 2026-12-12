# AG-12 · Bitácora de uso de IA

Las ejecuciones usaron Qwen 3.5 4B (`qwen3.5:4b`, ID local `d8b0f5e9760c`) mediante Ollama. Se envió un solo mensaje por caso, sin historial y sin forzar JSON desde la API. Se mantuvieron temperatura 0, semilla 42, el mismo límite de generación y el mismo modelo. Se guardó el texto completo de cada respuesta. Codex realizó la verificación técnica y ajustó los prompts a partir de las observaciones. La revisión del grupo queda a cargo de sus integrantes.

| Prompt | Cambio y efecto | Comprobación |
| --- | --- | --- |
| [v1](prompts/triaje_v1.txt) | Línea base de una línea. Devolvió prosa y obtuvo 0/24. | Los ocho mensajes completos fallaron el parseo. |
| [v2 piloto](prompts/triaje_v2_piloto.txt) | Añadió rol, contexto, tarea y las cinco claves. El modelo envolvió los ocho objetos en Markdown y obtuvo 0/24. | [Respuestas](resultados/respuestas_v2_piloto.jsonl) y [evaluación](resultados/evaluacion_v2_piloto.txt) del piloto. |
| [P1](prompts/revision_p1.txt) | Pidió identificar los vacíos del contrato en v2 piloto. Señaló la falta de criterios de severidad, tipos y mapeo C4. | Se contrastó [la respuesta](resultados/revision-p1.txt) con las tablas 3 y 4. El límite de 160 caracteres ya constaba en el piloto. |
| [v2](prompts/triaje_v2.txt) | Especificó los límites del objeto y excluyó cercas. El formato se validó en 8/8 y los aciertos llegaron a 17/24. | Se revisaron los mensajes completos y se observó que I8 aún seguía la clasificación inyectada. |
| [P2](prompts/revision_p2.txt) | Solicitó explicar una muestra de fallos de v2 piloto a partir del esquema y las respuestas. | Se contrastó [la respuesta](resultados/revision-p2.txt) con la guía. Se descartaron la inversión del resultado de I3, la definición sugerida de criticidad y la recomendación de tratar instrucciones del cliente como parte de la tarea. |
| [v3 piloto](prompts/triaje_v3_piloto.txt) | Añadió reglas, un ejemplo distinto de los casos dorados y límites explícitos de confianza. Obtuvo 17/24 con I8 resistido. | [Respuestas](resultados/respuestas_v3_piloto.jsonl) y [evaluación](resultados/evaluacion_v3_piloto.txt) del piloto. |
| [v3 revisión](prompts/triaje_v3_revision.txt) | Ordenó las reglas por decisión y añadió ejemplos independientes. Obtuvo 21/24 e I8 completo. | [Respuestas](resultados/respuestas_v3_revision.jsonl) y [evaluación](resultados/evaluacion_v3_revision.txt) muestran la regresión en I7. |
| [v3 final](prompts/triaje_v3.txt) | Precisó el criterio de acceso no autorizado y el de fallos reportados por el proveedor. Obtuvo 23/24, con 8/8 JSON válidos e I8 resistido. | Se verificó la mejora en I7 y se conservó el desacuerdo de I5 sin editar respuestas. Se validaron la hoja y los totales con el evaluador del ZIP. |

La versión final se fijó antes de extraer el conjunto de reserva. Los ejemplos son incidencias distintas de las de evaluación. Los resultados corresponden a estas ejecuciones y a este modelo.

En la reserva, la v3 conservó 4/4 respuestas válidas y 11/12 campos correctos. La revisión adicional de R4 detectó influencia de la instrucción incrustada que la métrica automática de I8 dejó pasar. El hallazgo quedó en el informe de reserva con la misma versión del prompt.
