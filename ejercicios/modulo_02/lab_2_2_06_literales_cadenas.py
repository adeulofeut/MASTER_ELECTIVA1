"""2.2.6 LAB — Literales de Python: Cadenas

Escenario
---------
Escribe un fragmento de código de una línea, utilizando la función print(), así como
los caracteres de nueva línea y de escape, para que coincida con el resultado esperado
que se muestra en la salida.

Salida esperada
---------------
    "Estoy"
    "" aprendiendo ""
    \"\"\"Python\"\"\"
"""

SALIDA_ESPERADA = '"Estoy"\n"" aprendiendo ""\n"""Python"""'


def salida() -> str:
    """Devuelve el texto exacto que debe imprimir el laboratorio."""
    return "\"Estoy\"\n\"\" aprendiendo \"\"\n\"\"\"Python\"\"\""


if __name__ == "__main__":
    # Una sola línea de código, como pide el enunciado.
    print("\"Estoy\"\n\"\" aprendiendo \"\"\n\"\"\"Python\"\"\"")
