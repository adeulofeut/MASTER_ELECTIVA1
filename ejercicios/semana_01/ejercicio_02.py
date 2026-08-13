"""Ejercicio 02 — FizzBuzz del 1 a n."""


def fizzbuzz(n: int) -> list[str | int]:
    """Devuelve la secuencia FizzBuzz de 1 a n (lista vacía si n < 1)."""
    resultado: list[str | int] = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            resultado.append("FizzBuzz")
        elif i % 3 == 0:
            resultado.append("Fizz")
        elif i % 5 == 0:
            resultado.append("Buzz")
        else:
            resultado.append(i)
    return resultado


if __name__ == "__main__":
    print(fizzbuzz(15))
