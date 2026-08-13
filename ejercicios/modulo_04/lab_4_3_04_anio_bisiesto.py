"""4.3.4 LAB — Un año bisiesto: escribiendo tus propias funciones

Escenario
---------
Tu tarea es escribir y probar una función que toma un argumento (un año) y devuelve True
si el año es un año bisiesto, o False si no lo es.

La semilla de la función ya se muestra en el código esqueleto del editor. El curso trae
un código de prueba con dos listas: una con los datos de prueba y otra con los resultados
esperados, que avisa si alguno de los resultados no es válido.
"""


def is_year_leap(year: int) -> bool:
    """Devuelve True si `year` es bisiesto en el calendario gregoriano."""
    if year % 4 != 0:
        return False
    if year % 100 != 0:
        return True
    return year % 400 == 0


if __name__ == "__main__":
    test_data = [1900, 2000, 2016, 1987]
    test_results = [False, True, True, False]

    for i in range(len(test_data)):
        yr = test_data[i]
        print(yr, "->", end=" ")
        result = is_year_leap(yr)
        if result == test_results[i]:
            print("OK")
        else:
            print("¡Falló!")
