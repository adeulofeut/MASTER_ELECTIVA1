"""3.2.4 LAB — Adivina el número secreto

Escenario
---------
Un mago junior ha elegido un número secreto y lo ha escondido en una variable llamada
secret_number. Quiere que todos los que ejecutan su programa jueguen el juego Adivina el
número secreto. ¡Quienes no adivinen el número quedarán atrapados en un bucle sin fin!

Tu tarea es completar el código de tal manera que:

- pida al usuario que ingrese un número entero;
- utilice un bucle while;
- compruebe si el número ingresado es el mismo que el número escogido por el mago. Si es
  diferente, el usuario debe ver el mensaje "¡Ja, ja! ¡Estás atrapado en mi bucle!" y se
  le solicitará que ingrese un número nuevamente. Si coincide, el número debe imprimirse
  en la pantalla y el mago debe decir: "¡Bien hecho, muggle! Eres libre ahora."

Nota: el valor de secret_number viene fijo en el esqueleto del editor de NetAcad; aquí se
deja como constante del módulo para poder ejecutarlo y probarlo.
"""

SECRET_NUMBER = 777
MENSAJE_ATRAPADO = "¡Ja, ja! ¡Estás atrapado en mi bucle!"
MENSAJE_LIBRE = "¡Bien hecho, muggle! Eres libre ahora."


def adivinar(intento: int, secreto: int = SECRET_NUMBER) -> str:
    """Devuelve el mensaje que corresponde a un intento del jugador."""
    if intento == secreto:
        return MENSAJE_LIBRE
    return MENSAJE_ATRAPADO


if __name__ == "__main__":
    print(
        """
+================================+
| ¡Bienvenido a mi juego, muggle!|
| Ingresa un número entero       |
| y adivina qué número he        |
| elegido para ti.               |
| Entonces, ¿cuál es el número   |
| secreto? |
+================================+
"""
    )

    numero = int(input("Ingresa tu número: "))

    while numero != SECRET_NUMBER:
        print(MENSAJE_ATRAPADO)
        numero = int(input("Ingresa tu número: "))

    print("¡Lo lograste, muggle! El número secreto es:", SECRET_NUMBER)
    print(MENSAJE_LIBRE)
