import pytest
from calculator import Calculator

@pytest.fixture()
def calc():
    return Calculator()

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (-5, 5, 0),
    (10.5, 4.5, 15.0),
])
def test_add(calc, a, b, expected):
    assert calc.add(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (10, 2, 5),
    (5, -1, -5),
    (9, 3, 3),
])
def test_divide(calc, a, b, expected):
    assert calc.divide(a, b) == expected

def test_divide_zero(calc):
    with pytest.raises(ZeroDivisionError):
        calc.divide(10, 0)

@pytest.mark.parametrize("number, expected", [
    (2, True),
    (3, True),
    (4, False),
    (17, True),
    (1, False),
    (0, False),
    (-10, False),
])
def test_is_prime(calc, number, expected):
    assert calc.is_prime_number(number) == expected
