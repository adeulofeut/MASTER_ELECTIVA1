"""2.4.7 LAB — Variables

Escenario
---------
Érase una vez en la Tierra de las Manzanas, Juan tenía tres manzanas, María tenía cinco
manzanas, y Adán tenía seis manzanas.

Tu tarea es:

- Crear las variables: john, mary y adam.
- Asignar valores a las variables. El valor debe ser igual al número de manzanas que
  cada quien tenía.
- Una vez almacenados los números en las variables, imprimir las variables en una línea,
  y separar cada una de ellas con una coma.
- Después crear una nueva variable llamada total_apples igual a la suma de las tres
  variables anteriores.
- Imprimir el valor almacenado en total_apples en la consola.
"""


def total_manzanas(john: int, mary: int, adam: int) -> int:
    """Suma las manzanas de los tres personajes."""
    return john + mary + adam


if __name__ == "__main__":
    john = 3
    mary = 5
    adam = 6

    print(john, mary, adam, sep=",")

    total_apples = john + mary + adam
    print(total_apples)
