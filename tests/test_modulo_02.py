"""Tests del Módulo 2, con los datos de prueba oficiales de cada LAB."""

import pytest

from ejercicios.modulo_02.lab_2_1_12_print_sep_end import SALIDA_ESPERADA, salida
from ejercicios.modulo_02.lab_2_1_13_formato_salida import FLECHA, escalar, lado_a_lado
from ejercicios.modulo_02.lab_2_2_06_literales_cadenas import (
    SALIDA_ESPERADA as CADENAS_ESPERADAS,
)
from ejercicios.modulo_02.lab_2_2_06_literales_cadenas import salida as salida_cadenas
from ejercicios.modulo_02.lab_2_4_07_variables_manzanas import total_manzanas
from ejercicios.modulo_02.lab_2_4_09_convertidor_millas_km import (
    kilometros_a_millas,
    millas_a_kilometros,
)
from ejercicios.modulo_02.lab_2_4_10_operadores_expresiones import polinomio
from ejercicios.modulo_02.lab_2_5_03_comentarios import horas_a_segundos
from ejercicios.modulo_02.lab_2_6_09_entradas_salidas_simples import operaciones
from ejercicios.modulo_02.lab_2_6_10_operadores_expresiones import fraccion_continua
from ejercicios.modulo_02.lab_2_6_11_hora_final import hora_final


def test_2_1_12_sep_y_end():
    assert salida() == SALIDA_ESPERADA
    assert salida() == "Programming***Essentials***in...Python"


def test_2_1_13_flecha_tiene_ocho_lineas():
    assert len(FLECHA.split("\n")) == 8


def test_2_1_13_escalar_mantiene_proporciones():
    escalada = escalar(FLECHA, 2)
    original = FLECHA.split("\n")
    lineas = escalada.split("\n")
    assert len(lineas) == len(original) * 2
    assert len(lineas[0]) == len(original[0]) * 2


def test_2_1_13_lado_a_lado_alinea_las_copias():
    doble = lado_a_lado(FLECHA, 2)
    anchos = {len(linea) for linea in doble.split("\n")}
    assert len(anchos) == 1, "todas las líneas deben quedar del mismo ancho"


def test_2_2_06_literales_de_cadena():
    assert salida_cadenas() == CADENAS_ESPERADAS
    assert salida_cadenas().split("\n") == ['"Estoy"', '"" aprendiendo ""', '"""Python"""']


def test_2_4_07_total_de_manzanas():
    assert total_manzanas(3, 5, 6) == 14


def test_2_4_09_convertidor():
    assert round(millas_a_kilometros(7.38), 2) == 11.88
    assert round(kilometros_a_millas(12.25), 2) == 7.61


@pytest.mark.parametrize("x, esperado", [(0, -1.0), (1, 3.0), (-1, -9.0)])
def test_2_4_10_polinomio(x, esperado):
    assert polinomio(float(x)) == esperado


def test_2_5_03_horas_a_segundos():
    assert horas_a_segundos(2) == 7200


def test_2_6_09_operaciones():
    assert operaciones(6, 3) == (9, 3, 18, 2)


def test_2_6_09_division_entre_cero_no_esta_protegida():
    with pytest.raises(ZeroDivisionError):
        operaciones(1, 0)


@pytest.mark.parametrize(
    "x, esperado",
    [
        (1, 0.6000000000000001),
        (10, 0.09901951266867294),
        (100, 0.009999000199950014),
        (-5, -0.19258202567760344),
    ],
)
def test_2_6_10_fraccion_continua(x, esperado):
    assert fraccion_continua(float(x)) == esperado


@pytest.mark.parametrize(
    "hora, minuto, duracion, esperado",
    [
        (12, 17, 59, (13, 16)),
        (23, 58, 642, (10, 40)),
        (0, 1, 2939, (1, 0)),
    ],
)
def test_2_6_11_hora_final(hora, minuto, duracion, esperado):
    assert hora_final(hora, minuto, duracion) == esperado
