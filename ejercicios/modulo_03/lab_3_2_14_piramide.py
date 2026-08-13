"""3.2.14 LAB — Fundamentos del bucle while

Escenario
---------
Un niño y su padre, un programador de computadoras, juegan con bloques de madera.
Están construyendo una pirámide en forma de pared: cada capa inferior contiene un bloque
más que la capa superior.

Tu tarea es escribir un programa que lea la cantidad de bloques que tienen los
constructores, y genere la altura de la pirámide que se puede construir con ellos.

Nota: la altura se mide por el número de capas completas. Si los constructores no tienen
la cantidad suficiente de bloques y no pueden completar la siguiente capa, terminan su
trabajo inmediatamente.

Datos de prueba
---------------
    6     ->  La altura de la pirámide: 3
    20    ->  La altura de la pirámide: 5
    1000  ->  La altura de la pirámide: 44
    2     ->  La altura de la pirámide: 1
"""


def altura_piramide(bloques: int) -> int:
    """Devuelve cuántas capas completas se pueden construir con `bloques` bloques.

    La capa n consume n bloques, así que se van restando capas crecientes mientras
    alcancen los bloques disponibles.
    """
    altura = 0
    siguiente_capa = 1

    while bloques >= siguiente_capa:
        bloques -= siguiente_capa
        altura += 1
        siguiente_capa += 1

    return altura


if __name__ == "__main__":
    blocks = int(input("Ingresa la cantidad de bloques: "))
    print("La altura de la pirámide:", altura_piramide(blocks))
