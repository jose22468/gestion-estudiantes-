import math
import pytest
from src.funciones import maxima_nota


def test_maxima_nota_empty():
    # Verifica que la función retorna None cuando la lista está vacía
    assert maxima_nota([]) is None


def test_maxima_nota_valores_validos():
    # Verifica que la función retorna la nota máxima de la lista
    notas = [1.2, 3.9, 4.8, 4.8]
    assert math.isclose(maxima_nota(notas), 4.8, rel_tol=1e-9)


def test_maxima_nota_extremos_0_5():
    # Verifica que la función maneja correctamente los extremos 0 y 5
    notas = [0, 5, 2.5]
    assert math.isclose(maxima_nota(notas), 5.0, rel_tol=1e-9)