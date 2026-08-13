"""3.2.11 LAB — La sentencia continue: el Lindo Devorador de Vocales

Escenario
---------
Igual que el laboratorio anterior, pero ahora:

- emplea la ejecución condicional y la instrucción continue para "devorar" las vocales
  A, E, I, O, U de la palabra ingresada;
- asigna las letras no consumidas a la variable word_without_vowels e imprime la variable.

El editor crea word_without_vowels con una cadena vacía. Utiliza la operación de
concatenación para combinar las letras seleccionadas en una cadena más larga durante los
siguientes giros del bucle.

Datos de prueba
---------------
    Gregory     ->  GRGRY
    abstemious  ->  BSTMS
    IOUEA       ->  (cadena vacía)
"""

VOCALES = "AEIOU"


def sin_vocales(palabra: str) -> str:
    """Devuelve la palabra en mayúsculas y sin vocales, como una sola cadena."""
    word_without_vowels = ""
    for letra in palabra.upper():
        if letra in VOCALES:
            continue
        word_without_vowels += letra
    return word_without_vowels


if __name__ == "__main__":
    word = input("Ingresa una palabra: ")
    word_without_vowels = ""

    for letra in word.upper():
        if letra in VOCALES:
            continue
        word_without_vowels += letra

    print(word_without_vowels)
