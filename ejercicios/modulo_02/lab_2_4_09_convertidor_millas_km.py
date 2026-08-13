"""2.4.9 LAB — Variables: un convertidor simple

Escenario
---------
Millas y kilómetros son unidades de longitud o distancia. Teniendo en mente que 1 milla
equivale aproximadamente a 1.61 kilómetros, complementa el programa en el editor para
que convierta de millas a kilómetros y de kilómetros a millas.

No se debe cambiar el código existente. Escribe tu código en los lugares indicados
con ###.

Código de esqueleto del editor
------------------------------
    kilometers = 12.25
    miles = 7.38

    miles_to_kilometers = ###
    kilometers_to_miles = ###

    print(miles, "millas son", round(miles_to_kilometers, 2), "kilómetros")
    print(kilometers, "kilómetros son", round(kilometers_to_miles, 2), "millas")
"""

MILLA_EN_KM = 1.61


def millas_a_kilometros(millas: float) -> float:
    """Convierte millas a kilómetros."""
    return millas * MILLA_EN_KM


def kilometros_a_millas(kilometros: float) -> float:
    """Convierte kilómetros a millas."""
    return kilometros / MILLA_EN_KM


if __name__ == "__main__":
    kilometers = 12.25
    miles = 7.38

    miles_to_kilometers = miles * 1.61
    kilometers_to_miles = kilometers / 1.61

    print(miles, "millas son", round(miles_to_kilometers, 2), "kilómetros")
    print(kilometers, "kilómetros son", round(kilometers_to_miles, 2), "millas")
