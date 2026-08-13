"""3.2.15 LAB — La hipótesis de Collatz

Escenario
---------
En 1937, Lothar Collatz formuló esta hipótesis (aún no comprobada):

1. toma cualquier número entero que no sea negativo y que no sea cero, y asígnale el
   nombre c0;
2. si es par, evalúa un nuevo c0 como c0 ÷ 2;
3. de lo contrario, si es impar, evalúa un nuevo c0 como 3 × c0 + 1;
4. si c0 ≠ 1, salta al punto 2.

La hipótesis dice que, independientemente del valor inicial de c0, el valor siempre
tiende a 1.

Escribe un programa que lea un número natural y ejecute los pasos anteriores siempre que
c0 sea diferente de 1. También debe contar los pasos necesarios para lograr el objetivo y
mostrar todos los valores intermedios de c0.

Datos de prueba
---------------
    15    ->  46, 23, 70, ... , 4, 2, 1 y luego "pasos = 17"
    16    ->  8, 4, 2, 1 y luego "pasos = 4"
    1023  ->  ... "pasos = 62"
"""


def secuencia_collatz(c0: int) -> list[int]:
    """Devuelve los valores intermedios de c0 hasta llegar a 1 (sin incluir el inicial)."""
    valores = []
    while c0 != 1:
        c0 = c0 // 2 if c0 % 2 == 0 else 3 * c0 + 1
        valores.append(c0)
    return valores


def pasos_collatz(c0: int) -> int:
    """Cuenta los pasos necesarios para que c0 llegue a 1."""
    return len(secuencia_collatz(c0))


if __name__ == "__main__":
    c0 = int(input("Ingresa un número natural: "))

    pasos = 0
    while c0 != 1:
        if c0 % 2 == 0:
            c0 //= 2
        else:
            c0 = 3 * c0 + 1
        print(c0)
        pasos += 1

    print("pasos =", pasos)
