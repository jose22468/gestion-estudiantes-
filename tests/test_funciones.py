import_fresh_module(name, fresh=, )mport math from src.funciones import promedio_notas import pytest 

def test_promedio_notas_empty(): assert promedio_notas([]) is None 

def test_promedio_notas_valores_validos(): notas = [4.0, 3.5, 5.0] esperado = (4.0 + 3.5 + 5.0) / 3 assert math.isclose(promedio_notas(notas), esperado, rel_tol=1e-9) 

def test_promedio_notas_valores_extremos(): notas = [0, 5] assert promedio_notas(notas) == 2.5 