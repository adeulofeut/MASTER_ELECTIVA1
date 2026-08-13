"""Tests del Módulo 3, con los datos de prueba oficiales de cada LAB."""

import pytest

from ejercicios.modulo_03.lab_3_1_06_comparacion_n_100 import es_mayor_o_igual_a_100
from ejercicios.modulo_03.lab_3_1_10_espatifilo import responder
from ejercicios.modulo_03.lab_3_1_11_calculadora_impuestos import calcular_impuesto
from ejercicios.modulo_03.lab_3_1_12_anio_bisiesto import tipo_de_anio
from ejercicios.modulo_03.lab_3_2_04_adivina_numero_secreto import (
    MENSAJE_ATRAPADO,
    MENSAJE_LIBRE,
    adivinar,
)
from ejercicios.modulo_03.lab_3_2_07_mississippi import conteo
from ejercicios.modulo_03.lab_3_2_09_chupacabra import es_palabra_secreta
from ejercicios.modulo_03.lab_3_2_10_devorador_vocales_feo import consonantes
from ejercicios.modulo_03.lab_3_2_11_devorador_vocales_lindo import sin_vocales
from ejercicios.modulo_03.lab_3_2_14_piramide import altura_piramide
from ejercicios.modulo_03.lab_3_2_15_collatz import pasos_collatz, secuencia_collatz
from ejercicios.modulo_03.lab_3_4_06_lista_sombrero import reemplazar_central
from ejercicios.modulo_03.lab_3_4_11_beatles import formacion_final
from ejercicios.modulo_03.lab_3_6_06_eliminar_repeticiones import sin_repeticiones


@pytest.mark.parametrize(
    "n, esperado",
    [(55, False), (99, False), (100, True), (101, True), (-5, False), (+123, True)],
)
def test_3_1_06_comparacion(n, esperado):
    assert es_mayor_o_igual_a_100(n) is esperado


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("espatifilo", "No, ¡quiero un gran Espatifilo!"),
        ("pelargonio", "¡Espatifilo!, ¡No pelargonio!"),
        ("Espatifilo", "Si, ¡El Espatifilo! es la mejor planta de todos los tiempos!"),
    ],
)
def test_3_1_10_espatifilo(entrada, esperado):
    assert responder(entrada) == esperado


@pytest.mark.parametrize(
    "ingreso, esperado",
    [(10000, 1244.0), (100000, 19470.0), (1000, 0.0), (-100, 0.0)],
)
def test_3_1_11_impuestos(ingreso, esperado):
    assert calcular_impuesto(float(ingreso)) == esperado


@pytest.mark.parametrize(
    "year, esperado",
    [
        (1999, "Año comun"),
        (1996, "Año bisiesto"),
        (1580, "No dentro del período del calendario gregoriano"),
        (2000, "Año bisiesto"),
        (1900, "Año comun"),
    ],
)
def test_3_1_12_tipo_de_anio(year, esperado):
    assert tipo_de_anio(year) == esperado


def test_3_2_04_adivina():
    assert adivinar(777, 777) == MENSAJE_LIBRE
    assert adivinar(123, 777) == MENSAJE_ATRAPADO


def test_3_2_07_conteo_mississippi():
    assert conteo(5) == [
        "1 Mississippi",
        "2 Mississippi",
        "3 Mississippi",
        "4 Mississippi",
        "5 Mississippi",
    ]


def test_3_2_09_palabra_secreta():
    assert es_palabra_secreta("chupacabra") is True
    assert es_palabra_secreta("Chupacabra") is False


@pytest.mark.parametrize(
    "palabra, esperado",
    [
        ("Gregory", ["G", "R", "G", "R", "Y"]),
        ("abstemious", ["B", "S", "T", "M", "S"]),
        ("IOUEA", []),
    ],
)
def test_3_2_10_devorador_feo(palabra, esperado):
    assert consonantes(palabra) == esperado


@pytest.mark.parametrize(
    "palabra, esperado",
    [("Gregory", "GRGRY"), ("abstemious", "BSTMS"), ("IOUEA", "")],
)
def test_3_2_11_devorador_lindo(palabra, esperado):
    assert sin_vocales(palabra) == esperado


@pytest.mark.parametrize(
    "bloques, esperado", [(6, 3), (20, 5), (1000, 44), (2, 1)]
)
def test_3_2_14_piramide(bloques, esperado):
    assert altura_piramide(bloques) == esperado


@pytest.mark.parametrize("c0, pasos", [(15, 17), (16, 4), (1023, 62)])
def test_3_2_15_collatz_pasos(c0, pasos):
    assert pasos_collatz(c0) == pasos


def test_3_2_15_collatz_secuencia_termina_en_uno():
    secuencia = secuencia_collatz(16)
    assert secuencia == [8, 4, 2, 1]


def test_3_4_06_reemplazar_central():
    assert reemplazar_central([1, 2, 3, 4, 5], 9) == [1, 2, 9, 4, 5]


def test_3_4_11_formacion_final():
    assert formacion_final(["Stu Sutcliffe", "Pete Best"]) == [
        "Ringo Starr",
        "John Lennon",
        "Paul McCartney",
        "George Harrison",
    ]


def test_3_6_06_sin_repeticiones():
    assert sin_repeticiones([1, 2, 4, 4, 1, 4, 2, 6, 2, 9]) == [1, 2, 4, 6, 9]


def test_3_6_06_conserva_el_orden_de_aparicion():
    assert sin_repeticiones([9, 1, 9, 3, 1]) == [9, 1, 3]
