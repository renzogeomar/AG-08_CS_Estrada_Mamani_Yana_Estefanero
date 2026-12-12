# AGENTS.md · RutaColca

## Proyecto
Plataforma de reservas de tours al valle del Colca. Python 3.12. Paquete `rutacolca/`.
Las reglas de negocio compartidas viven en `rutacolca/politica.py` (por ejemplo `LIMITE_AGENTE` y `MOTIVOS`):
**se importan, no se copian**.

## Cómo trabajar
1. Lee `specs/<historia>/spec.md` completa antes de escribir código. Si un caso borde no está
   en la especificación, pregunta o propónlo como escenario nuevo; no lo inventes en el código.
2. Primero las pruebas en `tests/` (derivadas de la especificación, nunca del código ya escrito);
   luego el código mínimo para que pasen (rojo → verde → refactorizar).
3. Trabaja por tareas pequeñas: una responsabilidad por vez (validar, calcular, derivar) y un commit
   por tarea con el identificador de la historia, por ejemplo `HU-RC-21: valida entradas`.
4. Una función de cálculo recibe datos y devuelve datos. No envía correos, no abre red ni archivos.
5. Haz solo lo que pide la historia. Si crees que falta algo (por ejemplo avisar al cliente), propónlo
   en el Pull Request como historia aparte.
6. En la descripción del Pull Request escribe lo que realmente ejecutaste (pruebas y compuertas) y
   marca qué partes generó la IA.

## Compuertas obligatorias (antes de proponer un cambio)
- `python calidad/verificar.py <modulo>` debe dar **7/7**. Un 94 % de cobertura no sustituye a las demás.
- Las pruebas del Pull Request no reemplazan a las de la especificación: se ejecutan también las de `tests/`.
- Una persona del equipo debe poder explicar cada línea antes de fusionar. Lo que nadie entiende no se fusiona.

## Prohibido
- Agregar dependencias que no estén en `calidad/dependencias_aprobadas.txt`. No instales paquetes
  «sugeridos» sin verificar que existen y que el equipo los aprobó. Tampoco uses `try/except ImportError`
  para esconder un paquete que falta.
- Usar `shell=True`, `eval`, `exec` o armar comandos con texto de usuario.
- Agregar efectos secundarios (correo, red, archivos) dentro de funciones de cálculo.
- Escribir a mano límites, montos o porcentajes que ya existen en `politica.py` (por ejemplo el límite del agente).
- Usar `float` para dinero: usa `Decimal` y `ROUND_HALF_UP` con dos decimales.
- Comparar con `>` donde la especificación dice «o más» (`>=`); revisa siempre los bordes exactos.
- Aceptar entradas sin validar: monto fuera de rango, horas negativas o motivo desconocido deben fallar con `ValueError`.
- Escribir pruebas copiando lo que el código ya devuelve. Si una prueba contradice la especificación, gana la especificación.
- Datos personales reales, claves o tokens en el código, las pruebas o los prompts.
