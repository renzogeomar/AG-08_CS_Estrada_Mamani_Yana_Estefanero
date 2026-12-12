# AG-15 · Revisar un Pull Request de la IA en RutaColca

- [Especificación HU-RC-21 (seis escenarios)](../../../specs/hu-rc-21/spec.md)
- [Revisión del Pull Request (incluye Paso 4)](revision-pr.md)
- [Pull Request propio y comentario de revisión](pr-propio.md)
- [Bitácora de IA](bitacora-ia.md)
- [AGENTS.md](../../../AGENTS.md)
- [Informe final (Word)](informe/Informe_AG15_RutaColca.docx)
- Salidas reales de pruebas y compuertas: [`salidas/`](salidas/) · Figuras: [`img/`](img/)

Reproducir: `pip install pytest pytest-cov ruff bandit radon` y luego `python calidad/verificar.py rutacolca.reembolso` (debe dar 7/7).
Con el borrador de la IA: `python calidad/verificar.py borrador_ia.reembolso_v0` (da 2/7).
