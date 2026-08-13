"""2.4.10 LAB — Operadores y expresiones

Escenario
---------
Observa el código en el editor: lee un valor float, lo coloca en una variable llamada x,
e imprime el valor de la variable llamada y. Tu tarea es completar el código para
evaluar la siguiente expresión:

    3x³ - 2x² + 3x - 1

El resultado debe ser asignado a y. Recuerda que la notación algebraica clásica muy
seguido omite el operador de multiplicación; aquí se debe incluir de manera explícita.

Código de esqueleto del editor
------------------------------
    x =   # Codifica tus datos de prueba aquí.
    x = float(x)
    # Escribe tu código aquí.
    print("y =", y)

Datos de prueba
---------------
    x = 0   ->  y = -1.0
    x = 1   ->  y = 3.0
    x = -1  ->  y = -9.0
"""


def polinomio(x: float) -> float:
    """Evalúa 3x³ - 2x² + 3x - 1."""
    return 3 * x**3 - 2 * x**2 + 3 * x - 1


if __name__ == "__main__":
    x = 1  # Codifica tus datos de prueba aquí.
    x = float(x)

    y = 3 * x**3 - 2 * x**2 + 3 * x - 1

    print("y =", y)
