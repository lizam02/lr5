
    
  
import pytest

from calculator import Calculator


calculator = Calculator()


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (-4, 6, 2),
        (0, 0, 0),
        (2.5, 1.5, 4.0),
    ],
)
def test_add(a, b, expected):
    assert calculator.add(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 2, 5),
        (9, 3, 3),
        (-8, 2, -4),
        (5, 2, 2.5),
    ],
)
def test_divide(a, b, expected):
    assert calculator.divide(a, b) == expected


@pytest.mark.parametrize("a", [5, -3, 0])
def test_divide_by_zero(a):
    with pytest.raises(ZeroDivisionError):
        calculator.divide(a, 0)


@pytest.mark.parametrize(
    "number, expected",
    [
        (2, True),
        (3, True),
        (17, True),
        (4, False),
        (1, False),
        (0, False),
        (-5, False),
        (21, False),
    ],
)
def test_is_prime_number(number, expected):
    assert calculator.is_prime_number(number) is expected

