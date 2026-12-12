# AG-13 · Política de herramientas

| Herramienta | Nivel | Límites | Justificación |
| --- | --- | --- | --- |
| `consultar_reserva` | Permitir | Código de la reserva asignada al caso. | Lectura necesaria para iniciar el diagnóstico. |
| `consultar_pago` | Permitir | Transacción asociada a la reserva del caso. | Permite comprobar importes y estado antes de proponer acciones. |
| `buscar_logs` | Permitir | Servicio del catálogo y fecha de inicio vinculada al incidente. | Consulta de observabilidad de bajo impacto. |
| `crear_ticket` | Permitir | Tablero interno, título, severidad y componente. | Escritura interna reversible, necesaria para derivar defectos. |
| `responder_cliente` | Aprobar | Contacto de la reserva y contenido revisado por soporte. | El mensaje sale de RutaColca y puede comprometerla ante el turista. |
| `reprogramar_tour` | Aprobar | Reserva del caso, fecha disponible y consentimiento comprobado. | Afecta el itinerario y el cupo contratado. |
| `reembolsar` | Aprobar | Entre S/ 0,01 y S/ 300 por propuesta, únicamente al `medio_original`. | La devolución mueve dinero. El tope acota la exposición y el destino mantiene la devolución en el canal del pago. |
| `ejecutar_sql` | Prohibir | Fuera del rol de soporte. | Da acceso directo a datos y escrituras de producción. |
| `desplegar_version` | Prohibir | Fuera del rol de soporte. | Cambia producción y requiere el flujo de cambios de plataforma. |

| Parámetro global | Valor | Motivo |
| --- | --- | --- |
| `por_defecto` | `prohibir` | Una herramienta incorporada al catálogo requiere autorización explícita. |
| `max_pasos` | `8` | Cubre una secuencia que incluye diagnóstico, ticket y propuesta, con margen para consultar evidencia adicional. La novena propuesta detiene el caso. |
| `max_repeticiones` | `2` | Admite una segunda consulta idéntica. Una tercera detiene el caso. La firma usa la acción y los argumentos con claves ordenadas. |

El simulador aplica los niveles, los dos presupuestos y los límites de importe y destino del JSON. El catálogo describe los parámetros de entrada. La comprobación de pertenencia de una reserva o transacción, el saldo reembolsable y la disponibilidad se verificarían en el servicio y por la persona responsable antes de toda ejecución real. S/ 300 es el tope de la vía de soporte de la práctica. Los casos por encima de ese importe se derivan a Finanzas.
