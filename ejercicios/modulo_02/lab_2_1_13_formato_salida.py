"""2.1.13 LAB — Dando formato a la salida

Escenario
---------
Te recomendamos encarecidamente que juegues con el código que hemos escrito y realices
algunos (quizás incluso destructivos) cambios. Siéntete libre de modificar cualquier
parte del código, pero hay una condición: aprende de tus errores y saca tus propias
conclusiones.

Intenta:

- minimizar el número de invocaciones de la función print() insertando \\n en las cadenas;
- hacer que la flecha sea el doble de grande (pero mantener las proporciones);
- duplicar la flecha, colocando ambas flechas una al lado de la otra; nota: una cadena
  se puede multiplicar usando el siguiente truco: "string" * 2 producirá "stringstring";
- eliminar cualquiera de las comillas y observar detenidamente la respuesta de Python;
  presta atención a dónde Python ve un error: ¿es este el lugar donde realmente existe?
- hacer lo mismo con algunos de los paréntesis;
- cambiar cualquiera de las palabras print por otra cosa que difiera solo en mayúsculas.

Código original del editor
--------------------------
    print("    *")
    print("   * *")
    print("  *   *")
    print(" *     *")
    print("***   ***")
    print("  *   *")
    print("  *   *")
    print("  *****")

Conclusiones del laboratorio
----------------------------
- Al quitar una comilla, Python reporta el error en una línea *posterior* a donde está
  realmente: la cadena sin cerrar se "come" el resto de la línea, y el intérprete solo
  se da cuenta cuando llega al final. El lugar que señala el error no es el lugar donde
  lo cometiste.
- Cambiar ``print`` por ``Print`` da NameError, no SyntaxError: Python distingue
  mayúsculas de minúsculas y busca un nombre que no existe.
"""

FLECHA = (
    "    *\n"
    "   * *\n"
    "  *   *\n"
    " *     *\n"
    "***   ***\n"
    "  *   *\n"
    "  *   *\n"
    "  *****"
)


def escalar(figura: str, factor: int = 2) -> str:
    """Amplía una figura ASCII manteniendo proporciones.

    Cada carácter se repite `factor` veces en horizontal y cada línea `factor` veces
    en vertical; si solo se duplicara en un eje la flecha saldría deformada.
    """
    lineas = []
    for linea in figura.split("\n"):
        ancha = "".join(caracter * factor for caracter in linea)
        lineas.extend([ancha] * factor)
    return "\n".join(lineas)


def lado_a_lado(figura: str, veces: int = 2, separacion: int = 3) -> str:
    """Coloca varias copias de la figura una al lado de la otra.

    Las líneas se rellenan con espacios hasta el ancho máximo antes de multiplicarlas;
    sin ese relleno, el truco "cadena" * 2 dejaría las copias desalineadas porque cada
    línea de la flecha tiene un largo distinto.
    """
    lineas = figura.split("\n")
    ancho = max(len(linea) for linea in lineas) + separacion
    return "\n".join((linea.ljust(ancho)) * veces for linea in lineas)


if __name__ == "__main__":
    # Una sola invocación de print() en lugar de ocho.
    print(FLECHA)

    print()
    print(escalar(FLECHA, 2))

    print()
    print(lado_a_lado(FLECHA, 2))
