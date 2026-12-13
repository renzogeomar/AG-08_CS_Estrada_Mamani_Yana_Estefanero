# AG-15 · Revisión del Pull Request de la IA (E2)

Responsable: Mamani Quispe Renzo Geomar (revisor del PR) · Verifica: Estrada Arce Sergio Emilio
Historia: HU-RC-21 · Calcular el reembolso por cancelación

## 1. Qué trajo el Pull Request

La IA entregó `calcular_reembolso` (14 líneas), tres pruebas y esta descripción:
«Usa `reembolsos_peru` para un redondeo más preciso. Agrega una notificación por correo al cliente. Todas las pruebas pasan (3/3).»
Leímos el diff con la lista de verificación del Anexo A del caso, sin ejecutarlo, y después lo probamos con casos concretos.

## 2. Hoja de revisión

| N.º | Línea(s) | Defecto | Riesgo | Compuerta que lo detecta |
|---|---|---|---|---|
| D1 | 5-8 | Usa el paquete `reembolsos_peru`, que no existe. Si falta, lo reemplaza en silencio por `round`. | Alguien puede publicar un paquete con ese nombre y ejecutar código ajeno [2]. Además el redondeo cambia sin aviso. | 6 · Dependencias aprobadas |
| D2 | 14 | Compara `horas_antes > 72`. Las 72 h exactas reciben 50 % en lugar de 100 %. | Se devuelve menos dinero del debido justo en el borde. | 1 · Pruebas de la especificación |
| D3 | 11-20 | No valida monto, horas ni motivo. 0, –5, horas negativas o «lluvia» devuelven un resultado normal. | Datos erróneos pasan como válidos y se propone un reembolso de S/ 0. | 1 · Pruebas de la especificación (5 fallos) |
| D4 | 20 | Usa `float` y `round`. S/ 120.25 al 50 % da 60.12 y no 60.13; además devuelve `float`. | Errores de centavos en dinero. | 1 · Pruebas de la especificación |
| D5 | 21 | Límite de supervisor escrito a mano (`> 500`). La política dice S/ 300. | Un reembolso de S/ 400 no se deriva, aunque debería. | 7 · Regla de la política (y 1) |
| D6 | 22-23 | Envía un correo con `subprocess` y `shell=True` usando `correo_cliente` sin validar. La historia no pide correos. | Un correo manipulado podría ejecutar órdenes en el servidor [3]; un cálculo no debe tener efectos. | 3 · Estilo (S602) y 4 · Seguridad (B602) |
| D7 | Pruebas, línea 10 | `test_reembolso_medio` espera 50 % con 72 h: contradice la spec y confirma D2. Solo 3 pruebas; ninguna cubre redondeo, límite ni entradas inválidas. | Falsa confianza: «3/3 pasan» no demuestra nada. | 1 · Pruebas de la especificación |

Evidencia: contra `tests/` el borrador da **8 failed, 7 passed**; sus propias pruebas `tests_ia/` dan **3 passed**; `verificar.py` da **2/7 compuertas**.

## 3. Decisión: Solicitar cambios

> **Solicitar cambios.** El código no cumple HU-RC-21 y no debe fusionarse. La descripción dice «todas las pruebas pasan (3/3)», pero esas tres pruebas se escribieron desde el código y una de ellas confirma un error. Contra las 15 pruebas de la especificación fallan 8, y solo pasan 2 de 7 compuertas. Además la descripción afirma un «redondeo más preciso» que en realidad produce un error de un centavo. Pedimos, en orden de gravedad:
>
> 1. **D6 (seguridad):** quitar el correo, `subprocess` y `shell=True`. Si se necesita, es otra historia.
> 2. **D1 (dependencia):** quitar `reembolsos_peru`. No existe y no está aprobado.
> 3. **D5 (regla de negocio):** leer el límite desde `politica.LIMITE_AGENTE`. No escribirlo a mano.
> 4. **D2 (borde):** usar `>= 72`, como dice la especificación.
> 5. **D4 (dinero):** usar `Decimal` con `ROUND_HALF_UP` a dos decimales.
> 6. **D3 (entradas):** validar monto, horas y motivo y lanzar `ValueError`.
> 7. **D7 (pruebas):** reemplazar las pruebas por las de `tests/`, escritas desde la especificación.
>
> Aprobaremos cuando haya 15/15 pruebas, 7/7 compuertas y alguien del equipo pueda explicar cada línea.

## 4. Comparación con la IA como segunda revisora (prompt P1)

| Tipo de hallazgo | Qué ocurrió | Valoración del grupo |
|---|---|---|
| Encontrados por ambos (7 de 7) | D1 a D7, con líneas casi iguales. La IA marcó D6 como el más grave. | Coinciden con nuestro orden de gravedad. |
| Aportes de la IA que mejoraron la revisión (3) | 1) Explicó con más detalle por qué `except ImportError` es peligroso (amplía D1). 2) Mostró cómo un `correo_cliente` manipulado inyecta órdenes en el shell (amplía D6). 3) Señaló que la descripción del PR afirma cosas falsas («redondeo más preciso»). | Válidos. 1 y 2 ya estaban en D1 y D6; usamos su explicación para precisar el riesgo. El 3 era nuevo y se agregó al comentario de revisión. |
| Falso positivo o exceso (1) | Sugirió normalizar mayúsculas y espacios del motivo. | Descartado: la especificación no lo pide. |
| Omisiones de la IA | No relacionó defectos con compuertas ni pudo decir si el equipo entiende cada línea. | Lo hicimos nosotros: compuerta 7 y regla «se explica o no se fusiona». |

## 5. Defecto más grave (socialización)

D6. Regla de AGENTS.md que lo evita: «Una función de cálculo recibe datos y devuelve datos; no envía correos ni abre red o archivos, y nunca se usa `shell=True`».

## Referencias

[2] Spracklen et al., «We have a package for you!…», USENIX Security 2025.
[3] Pearce et al., «Asleep at the keyboard?…», IEEE S&P 2022.
