"""2.6.10 LAB — Operadores y expresiones

Escenario
---------
Tu tarea es completar el código para poder evaluar la expresión que muestra el
laboratorio. El resultado debe ser asignado a y. Sé cauteloso, observa los operadores y
priorízalos. Utiliza cuantos paréntesis sean necesarios.

La expresión aparece en el curso como una imagen (una fracción continua). A partir de
los cuatro datos de prueba se confirma que es:

    y = 1 / (x + 1 / (x + 1 / (x + 1 / x)))

Datos de prueba
---------------
    x = 1    ->  y = 0.6000000000000001
    x = 10   ->  y = 0.09901951266867294
    x = 100  ->  y = 0.009999000199950014
    x = -5   ->  y = -0.19258202567760344
"""


def fraccion_continua(x: float) -> float:
    """Evalúa la fracción continua 1/(x + 1/(x + 1/(x + 1/x)))."""
    return 1 / (x + 1 / (x + 1 / (x + 1 / x)))


if __name__ == "__main__":
    x = float(input("Ingresa el valor de x: "))

    y = 1 / (x + 1 / (x + 1 / (x + 1 / x)))

    print("y =", y)
