# HU-RC-21 · Calcular el reembolso por cancelación

Como **agente de soporte** de RutaColca quiero **calcular el reembolso de una reserva cancelada**
para **proponer un monto correcto y saber si debe derivarlo a un supervisor**.

## Reglas
- Cancelación por **clima** u **operador**: se devuelve el 100 %.
- Cancelación del **cliente**: 72 h o más antes del tour → 100 %; de 24 h a menos de 72 h → 50 %; menos de 24 h → 0 %.
- El monto se calcula en soles con dos decimales, redondeando la mitad hacia arriba (S/ 60.125 → S/ 60.13).
- Si el monto supera el límite del agente (`politica.LIMITE_AGENTE`, S/ 300), se deriva a un supervisor.
- Entradas inválidas (monto ≤ 0 o > 10 000, horas negativas, motivo desconocido) se rechazan con `ValueError`.

## Criterios de aceptación
```gherkin
Escenario: cancelación del cliente con 72 horas exactas
  Dado un pago de S/ 120.00
  Cuando el cliente cancela 72 horas antes
  Entonces el reembolso es S/ 120.00 (100 %) y no se deriva

Escenario: cancelación del cliente con 30 horas
  Dado un pago de S/ 120.25
  Cuando el cliente cancela 30 horas antes
  Entonces el reembolso es S/ 60.13 (50 %)

Escenario: cancelación por clima de un tour caro
  Dado un pago de S/ 520.00
  Cuando el operador cancela por clima
  Entonces el reembolso es S/ 520.00 y se deriva a un supervisor

Esquema del escenario: 4. Inicio del tramo de media devolución
  Dado un pago de S/ 100.00
  Cuando el cliente cancela <horas> horas antes
  Entonces recibe S/ <total> y no se deriva
  Ejemplos:
    | horas | total |
    | 23.99 | 0.00  |
    | 24    | 50.00 |
    | 71.99 | 50.00 |

Esquema del escenario: 5. Datos inválidos
  Dado un pago de S/ <pago> y una anticipación de <horas> horas
  Cuando se calcula el reembolso por <motivo>
  Entonces se lanza ValueError sin emitir un monto
  Ejemplos:
    | pago     | horas | motivo  |
    | 10000.01 | 24    | cliente |
    | 0        | 24    | cliente |
    | 100      | -1    | clima   |
    | 100      | 24    | lluvia  |

Esquema del escenario: 6. Derivación sobre el importe redondeado
  Dado un pago de S/ <pago>
  Cuando el cliente cancela 30 horas antes
  Entonces se devuelven S/ <total> y la derivación es <derivar>
  Ejemplos:
    | pago   | total  | derivar |
    | 600.00 | 300.00 | no      |
    | 600.01 | 300.01 | sí      |
```
