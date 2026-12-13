# RutaColca · HU-RC-21

Lee specs/hu-rc-21/spec.md, rutacolca/politica.py y tests/test_reembolso.py antes de proponer cambios.
Primero reproduce el fallo. Implementa una responsabilidad, revisa el diff y repite las pruebas antes del siguiente cambio. Documenta la asistencia y las correcciones.

- No cambies las pruebas del docente ni sus umbrales. Contrasta cada expectativa con Gherkin.
- Rechaza montos fuera de rango, horas negativas y motivos ajenos a MOTIVOS con ValueError.
- Usa Decimal y ROUND_HALF_UP a céntimos. Prohíbe float para dinero.
- Incluye las 24 y 72 horas en sus tramos respectivos. Compara el resultado redondeado con LIMITE_AGENTE sin duplicarlo.
- No añadas dependencias sin aprobación ni alternativas silenciosas.
- La función solo calcula. Prohibidos correo, archivos, red, shell=True, eval y exec.
- Usa datos ficticios. No incluyas secretos.

Ejecuta python -m pytest -q tests tests_grupo y python calidad/verificar.py rutacolca.reembolso.
Exige las 15 pruebas oficiales, las adicionales y las siete compuertas. Una persona debe explicar y aprobar el cambio antes de fusionar.
