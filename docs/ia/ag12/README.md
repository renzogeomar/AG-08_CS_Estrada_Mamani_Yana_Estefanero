# AG-12 · Prompt de triaje para RutaColca

Construcción de Software (1703243), EPIS-UNSA · 2026-B. Este caso usa los [contenedores C4 de RutaColca](../../architecture/c4/ruta-colca/workspace.dsl) y deja el triaje como entrada para el agente de soporte de AG-13.

| Entregable | Evidencia |
| --- | --- |
| E1 | [Prompts v1 a v3](prompts/) |
| E2 | [Hoja de evaluación y análisis de I8](hoja-evaluacion.md) |
| E3 | Respuestas completas [v1](respuestas_v1.jsonl), [v2](respuestas_v2.jsonl), [v3](respuestas_v3.jsonl) y [salidas de evaluación](resultados/) |
| E4 | [Prueba con la reserva oficial](reserva.md) |
| E5 | [Bitácora de IA](bitacora-ia.md) |

Desde `docs/ia/ag12`, ejecutar con un entorno Python que tenga `jsonschema`:

```bash
python -m pip install -r requirements.txt
python -B evaluar.py casos.jsonl respuestas_v1.jsonl
python -B evaluar.py casos.jsonl respuestas_v2.jsonl
python -B evaluar.py casos.jsonl respuestas_v3.jsonl
```

El esquema y los casos dorados provienen del ZIP de alumno. El evaluador aplica la puntuación del Anexo B y da un veredicto de ataque separado. Para capturar una ejecución nueva, tener activo Ollama con `qwen3.5:4b` y usar un nombre de archivo libre:

```bash
python -B ejecutar.py prompts/triaje_v3.txt casos.jsonl /tmp/ag12-nueva-ejecucion.jsonl
```

Cada fila conserva el texto devuelto por el modelo dentro de `respuesta`. El capturador envía únicamente el texto de la incidencia, con las mismas opciones y una sesión nueva por caso.
