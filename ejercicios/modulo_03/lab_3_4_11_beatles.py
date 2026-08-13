"""3.4.11 LAB — Los fundamentos de las listas: los Beatles

Escenario
---------
La banda sufrió muchos cambios de formación, que culminaron en 1962 con John Lennon,
Paul McCartney, George Harrison y Richard Starkey (Ringo Starr).

Tu tarea es:

- paso 1: crear una lista vacía llamada beatles;
- paso 2: emplear el método append() para agregar a John Lennon, Paul McCartney y
  George Harrison;
- paso 3: emplear el bucle for y append() para pedirle al usuario que agregue a
  Stu Sutcliffe y Pete Best;
- paso 4: usar la instrucción del para eliminar a Stu Sutcliffe y Pete Best de la lista;
- paso 5: usar el método insert() para agregar a Ringo Starr al principio de la lista.
"""

FORMACION_INICIAL = ["John Lennon", "Paul McCartney", "George Harrison"]


def formacion_final(nuevos: list[str]) -> list[str]:
    """Reproduce los cinco pasos del laboratorio y devuelve la lista resultante.

    `nuevos` son los dos miembros que el usuario agrega (Stu Sutcliffe y Pete Best),
    que luego se eliminan.
    """
    beatles = []

    for miembro in FORMACION_INICIAL:
        beatles.append(miembro)

    for miembro in nuevos:
        beatles.append(miembro)

    del beatles[len(FORMACION_INICIAL):]

    beatles.insert(0, "Ringo Starr")
    return beatles


if __name__ == "__main__":
    # Paso 1
    beatles = []
    print("Paso 1:", beatles)

    # Paso 2
    beatles.append("John Lennon")
    beatles.append("Paul McCartney")
    beatles.append("George Harrison")
    print("Paso 2:", beatles)

    # Paso 3
    for _ in range(2):
        beatles.append(input("Nuevo miembro de la banda: "))
    print("Paso 3:", beatles)

    # Paso 4
    del beatles[3:5]
    print("Paso 4:", beatles)

    # Paso 5
    beatles.insert(0, "Ringo Starr")
    print("Paso 5:", beatles)

    print("La formación final es:", beatles)
