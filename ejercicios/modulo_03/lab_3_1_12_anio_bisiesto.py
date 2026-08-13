"""3.1.12 LAB — Fundamentos de la sentencia if-elif-else

Escenario
---------
Desde la introducción del calendario Gregoriano (en 1582), se utiliza la siguiente regla
para determinar el tipo de año:

- si el número del año no es divisible entre cuatro, es un año común;
- de lo contrario, si el número del año no es divisible entre 100, es un año bisiesto;
- de lo contrario, si el número del año no es divisible entre 400, es un año común;
- de lo contrario, es un año bisiesto.

El código debe mostrar uno de los dos mensajes posibles según el valor ingresado, y
verificar si el año ingresado cae en la era Gregoriana.

Datos de prueba
---------------
    1999  ->  Año comun
    1996  ->  Año bisiesto
    1580  ->  No dentro del período del calendario gregoriano

Nota: los mensajes están escritos tal como aparecen en la salida esperada del curso
("Año comun", sin tilde), no como en el texto del enunciado ("Año Común").
"""

INICIO_GREGORIANO = 1582


def tipo_de_anio(year: int) -> str:
    """Devuelve el mensaje que corresponde al año dado."""
    if year < INICIO_GREGORIANO:
        return "No dentro del período del calendario gregoriano"
    if year % 4 != 0:
        return "Año comun"
    if year % 100 != 0:
        return "Año bisiesto"
    if year % 400 != 0:
        return "Año comun"
    return "Año bisiesto"


if __name__ == "__main__":
    year = int(input("Ingresa un año: "))
    print(tipo_de_anio(year))
