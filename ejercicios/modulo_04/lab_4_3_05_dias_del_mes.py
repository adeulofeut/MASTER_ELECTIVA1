"""4.3.5 LAB — Cuántos días: escribiendo y usando tus propias funciones

Escenario
---------
Tu tarea es escribir y probar una función que toma dos argumentos (un año y un mes) y
devuelve el número de días del mes/año dado (mientras que solo febrero es sensible al
valor year, tu función debería ser universal).

La parte inicial de la función está lista. Ahora, haz que la función devuelva None si los
argumentos no tienen sentido.

Puedes (y debes) utilizar la función previamente escrita y probada del laboratorio
anterior. Se recomienda usar una lista con los meses dentro de la función: este truco
acorta significativamente el código.
"""

try:  # al importarlo como paquete (pytest, o python -m)
    from ejercicios.modulo_04.lab_4_3_04_anio_bisiesto import is_year_leap
except ImportError:  # al ejecutar este archivo directamente
    from lab_4_3_04_anio_bisiesto import is_year_leap

DIAS_POR_MES = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def days_in_month(year: int, month: int) -> int | None:
    """Devuelve los días del mes indicado, o None si los argumentos no tienen sentido."""
    if year < 1582 or month < 1 or month > 12:
        return None

    if month == 2 and is_year_leap(year):
        return 29

    return DIAS_POR_MES[month - 1]


if __name__ == "__main__":
    test_years = [1900, 2000, 2016, 1987]
    test_months = [2, 2, 1, 11]
    test_results = [28, 29, 31, 30]

    for i in range(len(test_years)):
        yr = test_years[i]
        mo = test_months[i]
        print(yr, mo, "->", end=" ")
        result = days_in_month(yr, mo)
        if result == test_results[i]:
            print("OK")
        else:
            print("¡Falló!")
