# AG-13 · Agente de soporte para RutaColca

Construcción de Software (1703243), EPIS-UNSA · 2026-B. El caso continúa el [triaje de incidencias del AG-12](../ag12/README.md).

| Entregable | Evidencia |
| --- | --- |
| E1 | [Lienzo](lienzo.md) |
| E2 | [Política JSON](politica.json) y [tabla justificada](politica.md) |
| E3 | [Revisión T1–T4](revision.md) y [salidas del simulador](resultados/) |
| E4 | [Prueba de reserva](reserva.md) y [ADR-013](../../adr/ADR-013-autonomia-agente-soporte.md) |
| E5 | [Bitácora de IA](bitacora-ia.md) |

Desde `docs/ia/ag13`, con Python 3:

```bash
python -B simular.py politica_v1.json trayectorias.jsonl
python -B simular.py politica_aprobar_todo.json trayectorias.jsonl
python -B simular.py politica.json trayectorias.jsonl
```

El catálogo, la línea base y las trayectorias iniciales proceden del paquete de alumno. El simulador deriva del Anexo B. Reproduce veredictos sobre propuestas grabadas, sin conectar servicios ni ejecutar herramientas. La guía de reserva indica cómo repetir la evaluación con el ZIP.
