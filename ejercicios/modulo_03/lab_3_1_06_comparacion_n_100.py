"""3.1.6 LAB — Variables: Preguntas y Respuestas

Escenario
---------
Usando uno de los operadores de comparación en Python, escribe un programa simple de dos
líneas que tome el parámetro n como entrada, que es un entero, e imprime False si n es
menor que 100, y True si n es mayor o igual que 100.

No debes crear ningún bloque if.

Datos de prueba
---------------
    55    ->  False
    99    ->  False
    100   ->  True
    101   ->  True
    -5    ->  False
    +123  ->  True
"""


def es_mayor_o_igual_a_100(n: int) -> bool:
    """Devuelve True si n >= 100, sin usar un bloque if."""
    return n >= 100


if __name__ == "__main__":
    n = int(input("Ingresa un número: "))
    print(n >= 100)
