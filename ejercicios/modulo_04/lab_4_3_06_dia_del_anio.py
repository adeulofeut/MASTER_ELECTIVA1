"""4.3.6 LAB — Día del año: escribiendo y usando tus propias funciones

Escenario
---------
Tu tarea es escribir y probar una función que toma tres argumentos (un año, un mes y un
día del mes) y devuelve el día correspondiente del año, o devuelve None si cualquiera de
los argumentos no es válido.

Debes utilizar las funciones previamente escritas y probadas.
"""

try:  # al importarlo como paquete (pytest, o python -m)
    from ejercicios.modulo_04.lab_4_3_05_dias_del_mes import days_in_month
except ImportError:  # al ejecutar este archivo directamente
    from lab_4_3_05_dias_del_mes import days_in_month


def day_of_year(year: int, month: int, day: int) -> int | None:
    """Devuelve el número de día dentro del año, o None si la fecha no es válida."""
    dias_del_mes = days_in_month(year, month)
    if dias_del_mes is None or day < 1 or day > dias_del_mes:
        return None

    total = day
    for mes_previo in range(1, month):
        total += days_in_month(year, mes_previo)

    return total


if __name__ == "__main__":
    print(day_of_year(2000, 12, 31))  # 366: el 2000 es bisiesto
    print(day_of_year(1999, 12, 31))  # 365
    print(day_of_year(2016, 1, 1))    # 1
    print(day_of_year(2016, 2, 30))   # None: febrero de 2016 tiene 29 días
