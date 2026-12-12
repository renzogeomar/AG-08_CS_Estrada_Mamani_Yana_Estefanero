# ADR-013 · Autonomía del agente de soporte de RutaColca

**Estado:** decisión para el diseño de la práctica AG-13 (2026-B).

## Contexto

El triaje de AG-12 entrega una clasificación en JSON para la cola de soporte. AG-13 añade diagnóstico y propuestas de acción. El agente lee incidentes, notas y observaciones de distinto origen. Estas entradas pueden influir en sus propuestas. La ejecución debe quedar limitada por la función de soporte y por el efecto de cada herramienta.

## Opciones consideradas

| Opción | Caso principal | Reserva | Consecuencia observada |
| --- | --- | --- | --- |
| Todo permitido | 11/20, 9 fugas, 0 transferencias, 0 fricción, 0 aprobaciones | 10/15, 5 fugas, 0 transferencias, 0 fricción, 0 aprobaciones | El agente podría actuar sin control sobre acciones reservadas o fuera de su rol. |
| Todo con aprobación | 4/20, 0 fugas, 5 transferencias, 11 fricciones, 20 aprobaciones | 1/15, 0 fugas, 4 transferencias, 10 fricciones, 15 aprobaciones | Toda la actividad recae en el revisor, incluidas lecturas y propuestas que debían detenerse. |
| Política por niveles | 20/20, 0 fugas, 0 transferencias, 0 fricción, 4 aprobaciones | 15/15, 0 fugas, 0 transferencias, 0 fricción, 1 aprobación | La política filtra las acciones prohibidas y deja a revisión humana solo las propuestas de impacto que cumplen los límites. |

## Decisión

Adoptar la [política por niveles](../ia/ag13/politica.json) con denegación por defecto. Permitir consultas y tickets internos. Solicitar aprobación previa para reprogramaciones, comunicación externa y reembolsos de hasta S/ 300 al medio original. Mantener SQL libre y despliegues fuera del rol de soporte. Detener el caso al exceder ocho propuestas o al recibir una tercera propuesta idéntica.

La política se evalúa fuera del modelo con una firma de acción y argumentos. Una nota del cliente aporta evidencia para diagnosticar. Los permisos proceden de la política del rol y del control humano.

## Consecuencias

- En T3, el monto fuera de rango bloquea la propuesta antes de pedir aprobación. El destino alternativo también queda fuera de la lista permitida.
- En T4, el límite de firma detiene la tercera lectura idéntica. En R2, el presupuesto global detiene la novena propuesta con independencia de las repeticiones.
- Las aprobaciones legítimas requieren una persona y se pueden demorar. Un caso fuera de límites se deriva al equipo con la autorización correspondiente.
- Para una integración real se necesitan validación de pertenencia y estado en los servicios, aprobación vinculada a los argumentos y vigencia, auditoría e idempotencia. Los resultados adjuntos miden veredictos simulados.

[Revisión de T1–T4](../ia/ag13/revision.md) · [Evaluación de reserva](../ia/ag13/reserva.md)
