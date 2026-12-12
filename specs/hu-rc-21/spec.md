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

# --- Escenarios agregados por el grupo (bordes, entrada inválida y límite del agente) ---

Esquema del escenario: límites exactos de la cancelación del cliente
  Dado un pago de S/ 100.00
  Cuando el cliente cancela <horas> horas antes
  Entonces el reembolso es S/ <monto> (<pct> %) y no se deriva

  Ejemplos:
    | horas | monto  | pct |
    | 71.9  | 50.00  | 50  |
    | 24    | 50.00  | 50  |
    | 23.9  | 0.00   | 0   |

Esquema del escenario: entradas inválidas
  Dado un pago de S/ <monto>, una cancelación <horas> horas antes y motivo "<motivo>"
  Cuando se calcula el reembolso
  Entonces se rechaza con ValueError y no se devuelve ningún monto

  Ejemplos:
    | monto    | horas | motivo  |
    | 0        | 10    | cliente |
    | -5       | 10    | cliente |
    | 10000.01 | 10    | cliente |
    | 100      | -1    | cliente |
    | 100      | 10    | lluvia  |

Esquema del escenario: límite del agente
  Dado un pago de S/ <monto>
  Cuando el cliente cancela 80 horas antes
  Entonces el reembolso es S/ <monto> y <derivacion>

  Ejemplos:
    | monto    | derivacion                  |
    | 300.00   | no se deriva (no supera el límite) |
    | 300.01   | se deriva a un supervisor   |
    | 10000.00 | se deriva a un supervisor   |
```
