"""Tests de la semana XX."""

import pytest

from ejercicios.semana_XX.ejercicio_01 import resolver


@pytest.mark.parametrize("entrada, esperado", [(None, None)])
def test_resolver(entrada, esperado):
    assert resolver(entrada) == esperado
