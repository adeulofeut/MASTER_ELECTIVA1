"""3.4.6 LAB — Los fundamentos de las listas

Escenario
---------
Había una vez un sombrero. El sombrero no contenía conejo, sino una lista de cinco
números: 1, 2, 3, 4 y 5.

Tu tarea es:

- escribir una línea de código que solicite al usuario que reemplace el número central
  en la lista con un número entero ingresado por el usuario (Paso 1);
- escribir una línea de código que elimine el último elemento de la lista (Paso 2);
- escribir una línea de código que imprima la longitud de la lista existente (Paso 3).
"""


def reemplazar_central(lista: list[int], valor: int) -> list[int]:
    """Devuelve una copia de la lista con su elemento central reemplazado."""
    nueva = list(lista)
    nueva[len(nueva) // 2] = valor
    return nueva


if __name__ == "__main__":
    hat_list = [1, 2, 3, 4, 5]

    # Paso 1: reemplaza el número central por uno ingresado por el usuario.
    hat_list[2] = int(input("Ingresa un número entero: "))

    # Paso 2: elimina el último elemento de la lista.
    del hat_list[-1]

    # Paso 3: imprime la longitud de la lista.
    print(len(hat_list))
