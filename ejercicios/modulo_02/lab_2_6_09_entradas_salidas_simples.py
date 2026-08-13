"""2.6.9 LAB — Entradas y salidas simples

Escenario
---------
Tu tarea es completar el código para evaluar los resultados de cuatro operaciones
aritméticas básicas. Los resultados deben imprimirse en la consola.

Es posible que no puedas proteger el código de un usuario que quiera dividir entre cero.
Está bien, no te preocupes por eso por ahora.

No se muestran datos de prueba: "eso sería demasiado simple".
"""


def operaciones(a: float, b: float) -> tuple[float, float, float, float]:
    """Devuelve (suma, resta, multiplicación, división) de a y b.

    La división levanta ZeroDivisionError si b es cero — el enunciado dice
    explícitamente que no hace falta protegerse de ese caso.
    """
    return a + b, a - b, a * b, a / b


if __name__ == "__main__":
    a = float(input("Ingresa el primer número: "))
    b = float(input("Ingresa el segundo número: "))

    print(a, "+", b, "=", a + b)
    print(a, "-", b, "=", a - b)
    print(a, "*", b, "=", a * b)
    print(a, "/", b, "=", a / b)
