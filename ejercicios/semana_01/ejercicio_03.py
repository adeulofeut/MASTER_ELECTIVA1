"""Ejercicio 03 — Contar vocales en un texto."""

VOCALES = set("aeiouáéíóúü")


def contar_vocales(texto: str) -> int:
    """Cuenta las vocales del texto, ignorando mayúsculas y contando acentos."""
    return sum(1 for caracter in texto.lower() if caracter in VOCALES)


if __name__ == "__main__":
    print(contar_vocales("Programación en Python"))
