"""3.2.10 LAB — La sentencia continue: el Feo Devorador de Vocales

Escenario
---------
La sentencia continue se usa para omitir el bloque actual y avanzar a la siguiente
iteración, sin ejecutar las sentencias dentro del bucle.

Diseña un programa que:

- pida al usuario ingresar una palabra y la convierta a mayúsculas (con el método
  upper(), del que se habla más adelante en el curso);
- utilice la ejecución condicional y la instrucción continue para "devorar" las vocales
  A, E, I, O, U de la palabra ingresada;
- imprima las letras no consumidas en la pantalla, cada una de ellas en una línea
  separada.

Datos de prueba
---------------
    Gregory     ->  G / R / G / R / Y   (una letra por línea)
    abstemious  ->  B / S / T / M / S
    IOUEA       ->  (no imprime nada)
"""

VOCALES = "AEIOU"


def consonantes(palabra: str) -> list[str]:
    """Devuelve las letras de la palabra, en mayúsculas, sin las vocales."""
    restantes = []
    for letra in palabra.upper():
        if letra in VOCALES:
            continue
        restantes.append(letra)
    return restantes


if __name__ == "__main__":
    word = input("Ingresa una palabra: ")

    for letra in word.upper():
        if letra in VOCALES:
            continue
        print(letra)
