"""4.3.8 LAB — Conversión del consumo de combustible

Escenario
---------
El consumo de combustible de un automóvil se puede expresar de muchas maneras. En Europa
se muestra como la cantidad de combustible consumido por cada 100 kilómetros; en los
EE. UU., como la cantidad de millas recorridas con un galón de combustible.

Tu tarea es escribir un par de funciones que conviertan l/100km a mpg (millas por galón),
y viceversa. Las funciones se llaman liters_100km_to_miles_gallon y
miles_gallon_to_liters_100km respectivamente, y toman un argumento (el valor
correspondiente a sus nombres).

Información de ayuda:
    1 milla = 1609.344 metros
    1 galón = 3.785411784 litros

Salida esperada
---------------
    60.31143162393162
    31.36194444444444
    23.52145833333333
    3.9007393587617467
    7.490910297239916
    10.009131205673757
"""

METROS_POR_MILLA = 1609.344
LITROS_POR_GALON = 3.785411784


def liters_100km_to_miles_gallon(liters: float) -> float:
    """Convierte litros por cada 100 km a millas por galón."""
    millas = 100 * 1000 / METROS_POR_MILLA
    galones = liters / LITROS_POR_GALON
    return millas / galones


def miles_gallon_to_liters_100km(miles: float) -> float:
    """Convierte millas por galón a litros por cada 100 km.

    El orden de las operaciones importa: agrupado de otra forma (por ejemplo
    100 * LITROS_POR_GALON / km) el último bit del float cambia y deja de coincidir
    con la salida esperada del curso para 31.4 mpg.
    """
    km_por_litro = miles * METROS_POR_MILLA / 1000 / LITROS_POR_GALON
    return 100 / km_por_litro


if __name__ == "__main__":
    print(liters_100km_to_miles_gallon(3.9))
    print(liters_100km_to_miles_gallon(7.5))
    print(liters_100km_to_miles_gallon(10.))
    print(miles_gallon_to_liters_100km(60.3))
    print(miles_gallon_to_liters_100km(31.4))
    print(miles_gallon_to_liters_100km(23.5))
