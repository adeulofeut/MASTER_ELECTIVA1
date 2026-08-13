"""3.6.6 LAB — Operaciones con listas: conceptos básicos

Escenario
---------
Imagina una lista simple que contiene algunos números enteros. Algunos de estos números
pueden estar repetidos, y esta es la clave. No queremos ninguna repetición: queremos que
sean eliminados.

Tu tarea es escribir un programa que elimine todas las repeticiones de números de la
lista. El objetivo es tener una lista en la que todos los números aparezcan no más de
una vez.

Nota: la lista original ya está dentro del código, no se ingresa desde el teclado.
Sugerencia: crea una nueva lista como área de trabajo temporal; no necesitas actualizar
la lista actual.

El curso no proporciona datos de prueba ("sería demasiado fácil").
"""


def sin_repeticiones(numeros: list[int]) -> list[int]:
    """Devuelve la lista sin repeticiones, conservando el orden de aparición.

    Se usa una lista auxiliar en vez de set() para no alterar el orden y para quedarse
    dentro de lo visto hasta este punto del curso.
    """
    resultado = []
    for numero in numeros:
        if numero not in resultado:
            resultado.append(numero)
    return resultado


if __name__ == "__main__":
    my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]

    print("La lista con repeticiones:", my_list)
    my_list = sin_repeticiones(my_list)
    print("La lista sin repeticiones:", my_list)
