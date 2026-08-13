"""Tests de la semana 01."""

import pytest

from ejercicios.semana_01.ejercicio_01 import clasificar
from ejercicios.semana_01.ejercicio_02 import fizzbuzz
from ejercicios.semana_01.ejercicio_03 import contar_vocales


@pytest.mark.parametrize(
    "numero, esperado",
    [(5, "positivo"), (-2, "negativo"), (0, "cero"), (1_000_000, "positivo")],
)
def test_clasificar(numero, esperado):
    assert clasificar(numero) == esperado


def test_fizzbuzz_primeros_quince():
    assert fizzbuzz(15) == [
        1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz",
        11, "Fizz", 13, 14, "FizzBuzz",
    ]


def test_fizzbuzz_entrada_no_positiva():
    assert fizzbuzz(0) == []
    assert fizzbuzz(-3) == []


@pytest.mark.parametrize(
    "texto, esperado",
    [
        ("", 0),
        ("xyz", 0),
        ("Python", 1),
        ("AEIOU", 5),
        ("Programación", 5),
    ],
)
def test_contar_vocales(texto, esperado):
    assert contar_vocales(texto) == esperado
