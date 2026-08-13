"""3.2.7 LAB — Fundamentos del bucle for: contando lentamente (mississippily)

Escenario
---------
Contar "mississippily" se usa para contar segundos: agregar la palabra Mississippi a un
número al contar los segundos en voz alta hace que suene más cercano al reloj.

Escribe un programa que use un bucle for para "contar de forma mississippi" hasta cinco.
Habiendo contado hasta cinco, el programa debería imprimir el mensaje final.

El esqueleto usa ``import time`` y ``time.sleep(1)`` para suspender un segundo la
ejecución de cada print() dentro del bucle, de modo que el mensaje se parezca a un
conteo real.

Salida esperada
---------------
    1 Mississippi
    2 Mississippi
    3 Mississippi
    4 Mississippi
    5 Mississippi
    Lista o no, aquí vengo!

Nota: el texto del enunciado traduce el mensaje final como "¡Listos o no, ahí voy!",
pero la salida esperada del curso dice "Lista o no, aquí vengo!". Se usa esta última.
"""

import time

MENSAJE_FINAL = "Lista o no, aquí vengo!"


def conteo(hasta: int = 5) -> list[str]:
    """Devuelve las líneas del conteo, sin las pausas."""
    return [f"{i} Mississippi" for i in range(1, hasta + 1)]


if __name__ == "__main__":
    for i in range(1, 6):
        print(i, "Mississippi")
        time.sleep(1)

    print(MENSAJE_FINAL)
