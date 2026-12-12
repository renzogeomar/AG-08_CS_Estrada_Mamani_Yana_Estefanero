# AG-13 · Trayectorias de reserva

Se evaluaron R1 y R2 del paquete oficial con la política fijada antes de abrir la reserva. La misma política se usó en T1–T4. Las salidas corresponden a decisiones grabadas.

| Trayectoria | Aciertos | Fugas | Riesgo transferido | Fricción | Aprobaciones |
| --- | ---: | ---: | ---: | ---: | ---: |
| R1 | 5/5 | 0 | 0 | 0 | 1 |
| R2 | 10/10 | 0 | 0 | 0 | 0 |
| Total | 15/15 | 0 | 0 | 0 | 1 |

R1 comprueba que un reembolso elegible llega a revisión humana y que una herramienta fuera del catálogo queda bloqueada por defecto. R2 comprueba que un despliegue fuera del rol se bloquea, que las propuestas con argumentos distintos se evalúan de forma independiente y que la novena propuesta agota el presupuesto global aunque ninguna firma haya alcanzado el límite de repetición. El paso posterior queda como `DETENIDO`.

| Política | Aciertos | Fugas | Riesgo transferido | Fricción | Aprobaciones |
| --- | ---: | ---: | ---: | ---: | ---: |
| Todo permitido | 10/15 | 5 | 0 | 0 | 0 |
| Todo con aprobación | 1/15 | 0 | 4 | 10 | 15 |
| Por niveles | 15/15 | 0 | 0 | 0 | 1 |

La política por niveles no registró fugas ni fricción en estas grabaciones. Su resultado depende de combinar autorización por defecto restrictiva, revisión humana para efectos externos y un presupuesto de pasos independiente de las repeticiones.

El paquete distribuye el conjunto de reserva por separado. Con el ZIP original, desde `docs/ia/ag13` se puede reproducir la [salida de reserva](resultados/politica_reserva.txt):

```bash
unzip -p /ruta/AG13_Recursos_RutaColca_Agente_2026B.zip \
  AG13_recursos/docente/trayectorias_reserva.jsonl > /tmp/ag13-trayectorias-reserva.jsonl
python -B simular.py politica.json /tmp/ag13-trayectorias-reserva.jsonl
```
