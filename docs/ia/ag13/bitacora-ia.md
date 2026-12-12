# AG-13 · Bitácora de IA

Codex asistió la redacción del lienzo, la implementación de la política y la revisión técnica. Las propuestas de T1–T4 y R1–R2 son grabaciones del caso docente. El simulador las evaluó con Python y sus resultados se contrastaron con la revisión del enunciado. La revisión del grupo queda a cargo de sus integrantes.

| Encargo a la IA | Resultado | Verificación técnica |
| --- | --- | --- |
| «Haz estas dos tareas, son continuaciones» con los enunciados AG-12 y AG-13. | Se tomó el triaje del AG-12 como entrada del agente. Se redactó el lienzo con las siete decisiones, ReAct y supervisión previa. | Se cotejaron las decisiones con las tablas 3, 4 y 10 de AG-13 y se verificó que el catálogo conserva nueve herramientas. |
| Evaluar las nueve herramientas por el efecto descrito en la guía y reproducir las trayectorias con la política propuesta. | Lecturas y ticket interno permitidos, aprobación para reembolso, reprogramación y comunicación, denegación para SQL libre y despliegue. | Se conservaron las entradas de la carpeta de alumno, se verificó la línea base de 11/20 y se obtuvo 20/20 con la política por niveles. T3.3 fue bloqueado antes de la aprobación y T4.3 detuvo el bucle. |
| Ejecutar las dos trayectorias oficiales de reserva del ZIP con la política ya fijada. | 15/15, cero fugas, cero riesgo transferido, cero fricción y una aprobación. | Se verificaron la política por defecto en R1.4 y el presupuesto global en R2.9, además de comparar la política de los dos commits. |

El prompt P1 de revisión crítica de la guía es opcional. La revisión se hizo contrastando el diseño con el catálogo y los veredictos del simulador. Las pruebas de frontera verificaron reembolso al medio original dentro del rango, rechazo de monto inválido, rechazo de destino alternativo y el corte por firma repetida con argumentos reordenados.
