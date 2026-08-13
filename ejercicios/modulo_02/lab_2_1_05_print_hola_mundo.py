"""2.1.5 LAB — Trabajando con la función print()

Escenario
---------
El comando print(), el cual es una de las directivas más sencillas de Python,
simplemente imprime una línea de texto en la pantalla.

En tu primer laboratorio:

- Utiliza la función print() para imprimir la línea ¡Hola, Mundo! en la pantalla.
  Usa comillas dobles alrededor de la cadena.
- Habiendo hecho eso, usa la función print() nuevamente, pero esta vez imprime tu nombre.
- Elimina las comillas dobles y ejecuta tu código. Mira la reacción de Python.
  ¿Qué tipo de error arroja?
- Luego, elimina los paréntesis, vuelve a colocar las comillas dobles y ejecuta tu
  código nuevamente. ¿Qué tipo de error arroja esta vez?
- Experimenta todo lo que puedas: cambia las comillas dobles a comillas simples, usa
  múltiples funciones print() en la misma línea, y luego en diferentes líneas.

Respuestas a las preguntas del laboratorio
------------------------------------------
- Sin las comillas, ``print(¡Hola, Mundo!)`` es un **SyntaxError**: Python intenta leer
  ¡Hola y Mundo! como nombres, y el signo de admiración no es un carácter válido en un
  identificador.
- Sin los paréntesis, ``print "¡Hola, Mundo!"`` también es un **SyntaxError**. En Python 3
  print es una función y necesita paréntesis; el mensaje sugiere justamente eso
  ("Missing parentheses in call to 'print'").
"""

NOMBRE = "Adrián"


def saludo() -> str:
    """Devuelve el texto que pide el laboratorio."""
    return "¡Hola, Mundo!"


if __name__ == "__main__":
    print("¡Hola, Mundo!")
    print(NOMBRE)
