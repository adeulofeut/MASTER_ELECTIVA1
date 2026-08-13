"""3.2.9 LAB — La sentencia break: atrapado en un bucle

Escenario
---------
La instrucción break se implementa para salir/terminar un bucle.

Diseña un programa que use un bucle while y le pida continuamente al usuario que ingrese
una palabra, a menos que ingrese "chupacabra" como la palabra secreta, en cuyo caso el
mensaje "Has dejado el bucle con éxito." debe imprimirse en la pantalla y el bucle debe
terminar.

No imprimas ninguna de las palabras ingresadas por el usuario. Utiliza el concepto de
ejecución condicional y la sentencia break.
"""

PALABRA_SECRETA = "chupacabra"
MENSAJE_SALIDA = "Has dejado el bucle con éxito."


def es_palabra_secreta(palabra: str) -> bool:
    """Indica si la palabra ingresada termina el bucle."""
    return palabra == PALABRA_SECRETA


if __name__ == "__main__":
    while True:
        palabra = input("Ingresa una palabra: ")
        if palabra == PALABRA_SECRETA:
            break

    print(MENSAJE_SALIDA)
