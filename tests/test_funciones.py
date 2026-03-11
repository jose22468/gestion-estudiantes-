import math
import pytest
from src.funciones import maxima_nota


def test_maxima_nota_empty():
    assert maxima_nota([]) is None


def test_maxima_nota_valores_validos():
    notas = [1.2, 3.9, 4.8, 4.8]
    assert math.isclose(maxima_nota(notas), 4.8, rel_tol=1e-9)


def test_maxima_nota_extremos_0_5():
    notas = [0, 5, 2.5]
    assert math.isclose(maxima_nota(notas), 5.0, rel_tol=1e-9)