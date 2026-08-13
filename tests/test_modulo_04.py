"""Tests del Módulo 4, con los datos de prueba oficiales de cada LAB."""

import pytest

from ejercicios.modulo_04.lab_4_3_04_anio_bisiesto import is_year_leap
from ejercicios.modulo_04.lab_4_3_05_dias_del_mes import days_in_month
from ejercicios.modulo_04.lab_4_3_06_dia_del_anio import day_of_year
from ejercicios.modulo_04.lab_4_3_07_numeros_primos import is_prime
from ejercicios.modulo_04.lab_4_3_08_consumo_combustible import (
    liters_100km_to_miles_gallon,
    miles_gallon_to_liters_100km,
)


@pytest.mark.parametrize(
    "year, esperado", [(1900, False), (2000, True), (2016, True), (1987, False)]
)
def test_4_3_04_anio_bisiesto(year, esperado):
    assert is_year_leap(year) is esperado


@pytest.mark.parametrize(
    "year, month, esperado",
    [(1900, 2, 28), (2000, 2, 29), (2016, 1, 31), (1987, 11, 30)],
)
def test_4_3_05_dias_del_mes(year, month, esperado):
    assert days_in_month(year, month) == esperado


@pytest.mark.parametrize("year, month", [(2000, 13), (2000, 0), (1500, 1)])
def test_4_3_05_argumentos_sin_sentido_devuelven_none(year, month):
    assert days_in_month(year, month) is None


@pytest.mark.parametrize(
    "year, month, day, esperado",
    [(2000, 12, 31, 366), (1999, 12, 31, 365), (2016, 1, 1, 1), (2016, 3, 1, 61)],
)
def test_4_3_06_dia_del_anio(year, month, day, esperado):
    assert day_of_year(year, month, day) == esperado


@pytest.mark.parametrize("year, month, day", [(2016, 2, 30), (2000, 13, 1), (2000, 1, 0)])
def test_4_3_06_fecha_invalida_devuelve_none(year, month, day):
    assert day_of_year(year, month, day) is None


def test_4_3_07_primos_hasta_20():
    primos = [n for n in range(2, 21) if is_prime(n)]
    assert primos == [2, 3, 5, 7, 11, 13, 17, 19]


@pytest.mark.parametrize("n", [-7, 0, 1])
def test_4_3_07_menores_que_dos_no_son_primos(n):
    assert is_prime(n) is False


def test_4_3_08_litros_a_millas_por_galon():
    assert liters_100km_to_miles_gallon(3.9) == 60.31143162393162
    assert liters_100km_to_miles_gallon(7.5) == 31.36194444444444
    assert liters_100km_to_miles_gallon(10.0) == 23.52145833333333


def test_4_3_08_millas_por_galon_a_litros():
    assert miles_gallon_to_liters_100km(60.3) == 3.9007393587617467
    assert miles_gallon_to_liters_100km(31.4) == 7.490910297239916
    assert miles_gallon_to_liters_100km(23.5) == 10.009131205673757
