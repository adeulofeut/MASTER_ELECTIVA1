"""2.5.3 LAB — Comentarios

Escenario
---------
El código en el editor contiene comentarios. Intenta mejorarlo: agrega o quita
comentarios donde consideres que sea apropiado (en ocasiones el remover un comentario
lo hace más legible), y cambia el nombre de las variables donde consideres que esto
mejorará la comprensión del código.

Código original del editor
--------------------------
    #este programa calcula los segundos en cierto número de horas determinadas
    # este programa fue escrito hace dos días
    a = 2 # número de horas
    seconds = 3600 # número de segundos en una hora
    print("Horas: ", a) #imprime el numero de horas
    # print("Segundos en Horas: ", a * seconds) # se imprime el numero de segundos
    #aquí también se debe de imprimir un "Adiós", pero el programador no tuvo tiempo
    #este el es fin del programa que calcula el numero de segundos en 2 horas

Qué se mejoró
-------------
- ``a`` pasa a llamarse ``horas``: el nombre ya dice qué contiene, así que el comentario
  al final de la línea sobra.
- Se elimina el comentario "escrito hace dos días": no aporta nada a quien lee el código.
- Se descomenta la línea que imprime los segundos, que era la razón de ser del programa.
- Se agrega el "Adiós" que faltaba.
- Los comentarios que repetían lo que la línea ya decía ("imprime el número de horas")
  desaparecen; queda solo el docstring que explica el propósito del programa.
"""

SEGUNDOS_POR_HORA = 3600


def horas_a_segundos(horas: int) -> int:
    """Convierte horas a segundos."""
    return horas * SEGUNDOS_POR_HORA


if __name__ == "__main__":
    # Calcula cuántos segundos hay en un número dado de horas.
    horas = 2

    print("Horas: ", horas)
    print("Segundos en Horas: ", horas * SEGUNDOS_POR_HORA)
    print("Adiós")
