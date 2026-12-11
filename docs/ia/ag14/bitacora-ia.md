# AG-14 · Bitácora de uso de IA

## Asistencia utilizada

- **Herramienta:** Copilot SDK en VS Code.
- **Prompt inicial del usuario:** «oe copilot realiza todo lo que pide en el laboratorio y comitealo por partes y no te pongas de colaborador cuantermines me avisas todo es del laboratorio ag14 y no comitteees el zip que solo nos sirve de referencia y tampoo el pdf».
- **Datos personales o credenciales incluidos:** ninguno.

## Trabajo asistido y verificación

| Actividad | Resultado asistido | Verificación realizada |
| --- | --- | --- |
| Clasificación de capacidades y diseño de `buscar_logs` | Se clasificaron herramientas, recursos, prompts y operaciones que no deben exponerse. | Revisado contra las doce capacidades y restricciones del enunciado. |
| Servidor MCP | Implementados cuatro tools, tres resources y dos prompts, con validación y anotaciones. | Contrato oficial del laboratorio: **9/9**; catálogo ≈ **847 tokens**; compilación Python correcta. |
| Protocolo | Se usó el explorador y el espía de stdio proporcionados en los recursos del alumno. | Tráfico confirma `server/discover`, `tools/list`, llamada estructurada y error `isError: true`. |
| Auditoría de terceros | Se ejecutó la auditoría estática y se comparó con la lectura manual. | **7 hallazgos, 5 de nivel alto; NO CONECTAR**. La revisión manual identificó un posible canal de salida en `notas` que la regla automática no etiqueta como exfiltración. |

No se conectó `tarifas-colca` a un host ni se copiaron archivos del material docente. La revisión final por integrantes del grupo queda pendiente; esta bitácora registra solo las verificaciones ejecutadas durante la asistencia.
