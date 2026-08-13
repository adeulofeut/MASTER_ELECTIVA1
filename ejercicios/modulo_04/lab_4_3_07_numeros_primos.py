"""4.3.7 LAB — Números primos: cómo encontrarlos

Escenario
---------
Un número natural es primo si es mayor que 1 y no tiene divisores más que 1 y sí mismo.

Tu tarea es escribir una función que verifique si un número es primo o no. La función:

- se llama is_prime;
- toma un argumento (el valor a verificar);
- devuelve True si el argumento es un número primo, y False de lo contrario.

Sugerencia: intenta dividir el argumento por todos los valores posteriores (comenzando
desde 2) y verifica el resto; si es cero, tu número no puede ser primo. Analiza
cuidadosamente cuándo deberías detener el proceso. La raíz cuadrada de x es lo mismo
que x ** 0.5.

Salida esperada
---------------
    2 3 5 7 11 13 17 19
"""


def is_prime(num: int) -> bool:
    """Indica si `num` es primo.

    Basta con probar divisores hasta la raíz cuadrada: si num = a * b y ambos factores
    fueran mayores que la raíz, su producto excedería num.
    """
    if num < 2:
        return False

    divisor = 2
    while divisor**2 <= num:
        if num % divisor == 0:
            return False
        divisor += 1

    return True


if __name__ == "__main__":
    for i in range(1, 20):
        if is_prime(i + 1):
            print(i + 1, end=" ")
    print()
