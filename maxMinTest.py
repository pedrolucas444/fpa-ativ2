import pytest
from main import maxmin_select

def test_elemento_unico():
    # Testa lista com apenas um elemento
    valores = [42]
    assert maxmin_select(valores, 0, 0) == (42, 42)

def test_dois_elementos():
    # Testa lista com dois elementos
    valores = [15, 3]
    assert maxmin_select(valores, 0, 1) == (3, 15)

def test_elementos_negativos():
    # Testa lista com números negativos
    valores = [-5, -1, -10]
    assert maxmin_select(valores, 0, 2) == (-10, -1)

def test_array_grande():
    # Testa lista grande
    valores = list(range(1000))
    assert maxmin_select(valores, 0, 999) == (0, 999)

def test_array_desordenado():
    # Testa lista desordenada
    valores = [7, 2, 9, 4, 1, 8, 3, 6, 5]
    assert maxmin_select(valores, 0, len(valores) - 1) == (1, 9)

def test_array_repetido():
    # Testa lista com valores repetidos
    valores = [5, 5, 5, 5, 5]
    assert maxmin_select(valores, 0, len(valores) - 1) == (5, 5)