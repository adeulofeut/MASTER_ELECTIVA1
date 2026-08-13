"""2.6.11 LAB — Operadores y expresiones – 2

Escenario
---------
La tarea es preparar un código simple para evaluar el tiempo final de un periodo de
tiempo dado, expresándolo en horas y minutos. La hora de inicio se da como un par de
horas (0..23) y minutos (0..59). El resultado debe ser mostrado en la consola.

Por ejemplo, si el evento comienza a las 12:17 y dura 59 minutos, terminará a las 13:16.

No te preocupes si tu código no es perfecto: está bien si acepta una hora inválida. Lo
más importante es que produzca una salida correcta acorde a la entrada dada.
Pista: utilizar el operador % puede ser clave para el éxito.

Datos de prueba
---------------
    12, 17, 59    ->  13 : 16
    23, 58, 642   ->  10 : 40
    0,  1,  2939  ->  1 : 0
"""


def hora_final(hora: int, minuto: int, duracion: int) -> tuple[int, int]:
    """Devuelve (hora, minuto) tras sumar `duracion` minutos a la hora de inicio.

    El total de minutos desde medianoche se reduce con % (24 * 60) para que la hora
    dé la vuelta correctamente al pasar de las 23:59.
    """
    total = hora * 60 + minuto + duracion
    total %= 24 * 60
    return total // 60, total % 60


if __name__ == "__main__":
    hour = int(input("Hora de inicio (horas): "))
    mins = int(input("Hora de inicio (minutos): "))
    dura = int(input("Duración del evento en minutos: "))

    h, m = hora_final(hour, mins, dura)
    print(h, ":", m)
