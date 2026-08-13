"""3.1.10 LAB — Operadores de comparación y ejecución condicional

Escenario
---------
Espatifilo, más comúnmente conocida como la planta de Cuna de Moisés o flor de la paz, es
una de las plantas para interiores más populares que filtra las toxinas dañinas del aire.

Escribe un programa que utilice el concepto de ejecución condicional, tome una cadena
como entrada y que:

- imprima "Si, ¡El Espatifilo! es la mejor planta de todos los tiempos!" si la cadena
  ingresada es "Espatifilo";
- imprima "No, ¡quiero un gran Espatifilo!" si la cadena ingresada es "espatifilo";
- imprima "¡Espatifilo!, ¡No [entrada]!" de lo contrario, donde [entrada] es la cadena
  que se tomó como entrada.

Datos de prueba
---------------
    espatifilo  ->  No, ¡quiero un gran Espatifilo!
    pelargonio  ->  ¡Espatifilo!, ¡No pelargonio!
    Espatifilo  ->  Si, ¡El Espatifilo! es la mejor planta de todos los tiempos!

Nota sobre la traducción
------------------------
El texto del curso en español dice "si la cadena ingresada es ESPATIFILIO (mayúsculas)",
pero los datos de prueba oficiales usan "Espatifilo" con solo la inicial en mayúscula.
Mandan los datos de prueba, que son los que evalúan el laboratorio.
"""


def responder(entrada: str) -> str:
    """Devuelve la respuesta del programa para la cadena ingresada."""
    if entrada == "Espatifilo":
        return "Si, ¡El Espatifilo! es la mejor planta de todos los tiempos!"
    if entrada == "espatifilo":
        return "No, ¡quiero un gran Espatifilo!"
    return "¡Espatifilo!, ¡No " + entrada + "!"


if __name__ == "__main__":
    planta = input("Ingresa el nombre de una planta: ")
    print(responder(planta))
