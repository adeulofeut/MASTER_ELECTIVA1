"""Ejercicio 01 — Clasificar un número como positivo, negativo o cero."""


def clasificar(n: int) -> str:
    """Devuelve 'positivo', 'negativo' o 'cero' según el signo de n."""
    if n > 0:
        return "positivo"
    if n < 0:
        return "negativo"
    return "cero"


if __name__ == "__main__":
    for valor in (7, -3, 0):
        print(valor, "->", clasificar(valor))
