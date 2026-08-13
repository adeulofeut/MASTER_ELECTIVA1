"""2.1.12 LAB — La función print() y sus argumentos

Escenario
---------
Modifica la primera línea de código en el editor, usando las palabras clave reservadas
``sep`` y ``end``, para que se obtenga la salida esperada. Emplea dos funciones print()
en el editor. No cambies nada en la segunda invocación del print().

Salida esperada
---------------
    Programming***Essentials***in...Python
"""

SALIDA_ESPERADA = "Programming***Essentials***in...Python"


def salida() -> str:
    """Reconstruye como cadena lo que imprimen los dos print() del laboratorio."""
    return "***".join(("Programming", "Essentials", "in")) + "..." + "Python"


if __name__ == "__main__":
    print("Programming", "Essentials", "in", sep="***", end="...")
    print("Python")
