# AG-15 · Revisión del Pull Request de la IA (HU-RC-21)

Grupo: Estrada Arce Sergio Emilio · Mamani Quispe Renzo Geomar · Yana Huanca Christian Alexander · Estefanero Palma Rodrigo.

## 1. Hoja de revisión (Paso 2)

| N.º | Línea(s) | Defecto | Riesgo | Compuerta que lo detecta |
| --- | --- | --- | --- | --- |
| D1 | 5-8 | Usa `reembolsos_peru`, un paquete que no existe, y si falta lo reemplaza en silencio por `round`. | Alguien puede registrar ese nombre y ejecutar código ajeno; el redondeo cambia sin aviso. | 6 · Dependencias aprobadas |
| D2 | 14 | `horas_antes > 72`: las 72 h exactas reciben 50 % en lugar de 100 %. | Se devuelve menos dinero del debido justo en el borde. | 1 · Pruebas de la spec |
| D3 | 11-20 | No valida monto, horas ni motivo: entradas inválidas devuelven un resultado en vez de `ValueError`. | Datos erróneos pasan como si fueran correctos. | 1 · Pruebas de la spec |
| D4 | 20 | Usa `float` y `round`: S/ 120.25 al 50 % da 60.12 (debe ser 60.13) y devuelve `float`. | Errores de centavos en dinero. | 1 · Pruebas de la spec |
| D5 | 21 | Límite escrito a mano (`> 500`); la política dice S/ 300 (`LIMITE_AGENTE`). | Reembolsos de S/ 300 a 500 no pasan por un supervisor. | 7 · Regla de la política (y 1) |
| D6 | 22-23 | Envía un correo con `subprocess` y `shell=True`, con `correo_cliente` sin validar; la historia no lo pide. | Inyección de comandos y un cálculo con efectos secundarios. | 3 · Estilo (S602) y 4 · Seguridad (B602) |
| D7 | tests_ia, línea 10 | `test_reembolso_medio` espera 50 % con 72 h: contradice la spec y confirma el error del código. Solo 3 pruebas, sin redondeo, límite ni entradas inválidas. | Falsa confianza («3/3 pasan»). | 1 · Pruebas de la spec (solo porque existen pruebas escritas desde la spec) |

## 2. Decisión (Paso 3): **Solicitar cambios**

Defectos por gravedad: D6, D1, D5, D2, D4, D3, D7. Pedimos: quitar el correo y `subprocess`; quitar `reembolsos_peru`; leer el límite de
`politica.LIMITE_AGENTE`; usar `>= 72`; usar `Decimal` con `ROUND_HALF_UP`; validar entradas con `ValueError`; y reemplazar las pruebas por las de la
especificación. Las 3 pruebas del PR y la frase «todas las pruebas pasan» no bastan: se escribieron desde el código, una confirma el error y el
borrador falla 8 de las 15 pruebas de la spec y 5 de las 7 compuertas.

## 3. Comparación con la IA como segunda revisora (prompt P1)

Detalle en el informe (sección 3.4). Resumen: la IA encontró los 7 defectos, aportó 3 observaciones extra válidas y 1 discutible (normalizar mayúsculas del motivo, que la spec no pide).

## 4. Resultado de la versión del grupo

`rutacolca/reembolso.py`: 15/15 pruebas de `tests/`, 15/15 de `tests_grupo/` y 7/7 compuertas. Salidas completas en `docs/ia/ag15/salidas/`.

## 5. Socialización (Paso 4)

- **Defecto más grave:** D6. El código envía un correo con `subprocess` y `shell=True` usando un dato del cliente sin validar; permite ejecutar órdenes en el servidor y la historia nunca pidió enviar correos.
- **Regla de AGENTS.md que lo habría evitado:** «Una función de cálculo recibe datos y devuelve datos; no envía correos ni abre red o archivos, y nunca se usa `shell=True`».

