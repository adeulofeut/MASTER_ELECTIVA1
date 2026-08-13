"""3.1.11 LAB — Fundamentos de la sentencia if-else

Escenario
---------
El Impuesto Personal de Ingresos (IPI) se evalúa con la siguiente regla:

- si el ingreso del ciudadano no era superior a 85,528 pesos, el impuesto era igual al
  18% del ingreso menos 556 pesos y 2 centavos (la exención fiscal);
- si el ingreso era superior a esa cantidad, el impuesto era igual a 14,839 pesos y 2
  centavos, más el 32% del excedente sobre 85,528 pesos.

Debe aceptar un valor de punto flotante (el ingreso) e imprimir el impuesto calculado,
redondeado a pesos totales con round().

Este país feliz nunca devuelve dinero a sus ciudadanos: si el impuesto calculado es menor
que cero, el impuesto es igual a cero.

Datos de prueba
---------------
    10000   ->  El impuesto es: 1244.0 pesos
    100000  ->  El impuesto es: 19470.0 pesos
    1000    ->  El impuesto es: 0.0 pesos
    -100    ->  El impuesto es: 0.0 pesos
"""

UMBRAL = 85528
EXENCION = 556.02
IMPUESTO_BASE = 14839.02


def calcular_impuesto(ingreso: float) -> float:
    """Calcula el IPI redondeado a pesos enteros; nunca devuelve un valor negativo."""
    if ingreso <= UMBRAL:
        impuesto = ingreso * 0.18 - EXENCION
    else:
        impuesto = IMPUESTO_BASE + (ingreso - UMBRAL) * 0.32

    if impuesto < 0:
        impuesto = 0.0

    return round(impuesto, 0)


if __name__ == "__main__":
    income = float(input("Ingresa el ingreso anual: "))
    print("El impuesto es:", calcular_impuesto(income), "pesos")
