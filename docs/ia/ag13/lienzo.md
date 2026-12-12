# AG-13 · Lienzo del agente de soporte

| Decisión | Aplicación en RutaColca | Concepto de teoría |
| --- | --- | --- |
| 1. Objetivo | Recibir una incidencia clasificada en AG-12, reunir evidencia y dejar un diagnóstico con un ticket o una propuesta. El caso termina cuando se registra el resultado, se deriva a una persona o se alcanza un límite. | El objetivo y la condición de salida acotan el bucle del agente. |
| 2. Arquetipo | ReAct. La reserva orienta la siguiente consulta y el resultado del pago o de los logs orienta el ticket o la propuesta. | Los pasos alternan propuesta y observación, con adaptación a los resultados intermedios. |
| 3. Herramientas | Consultas de reserva, pago y logs, y creación de tickets internos. Puede proponer reembolsos, reprogramaciones y mensajes para revisión humana. SQL libre y despliegues quedan fuera del rol de soporte. | El mínimo privilegio acota el efecto de cada herramienta al objetivo. |
| 4. Memoria | En corto plazo conserva objetivo, observaciones, firmas y veredictos del caso. Las notas del cliente se tratan como datos. En memoria procedimental quedan el contrato, los permisos, los topes y las reglas de escalamiento. | La memoria de trabajo orienta el diagnóstico y la memoria procedimental fija las reglas del agente. |
| 5. Estados y límites | Recibir → decidir → validar contrato → evaluar política → simular la acción o esperar aprobación → observar → decidir. Un bloqueo devuelve el motivo. El caso termina por objetivo resuelto, derivación, ocho propuestas previas o una tercera propuesta con la misma firma. | La máquina de estados fija transiciones y permite auditar el corte del bucle. |
| 6. Coordinación | Un agente para el diagnóstico y una política determinista fuera del modelo. Las tareas siguen una secuencia corta y comparten el historial de un solo caso. | La parsimonia evita coordinar varios agentes para un incidente de soporte. |
| 7. Humano | Nivel 2, «actúa con aprobación», para mensajes al cliente, cambios de fecha y reembolsos elegibles. El nivel 3, «actúa y reporta», queda acotado a las lecturas y los tickets internos autorizados. | La delegación progresiva exige supervisión previa cuando una acción afecta a terceros, reservas o dinero. |

La simulación usa propuestas y observaciones grabadas. `APROBAR` señala que la propuesta quedó pendiente de revisión. Antes de aprobar T1.6, por ejemplo, soporte tendría que constatar que el reembolso se confirmó y que el plazo del mensaje corresponde a la transacción.
