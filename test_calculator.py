import pytest
from calculator import add, subtract, multiply, fibonacci, is_even, divide


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
    assert add(-5, -3) == -8
    assert add(1000, -1000) == 0
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(0, 5) == 0
    assert multiply(-3, 4) == -12
    assert multiply(0.5, 4) == 2.0
    assert multiply(-2, -3) == 6


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5
    assert subtract(0, 0) == 0
    assert subtract(-5, -3) == -2
    assert subtract(100, 100) == 0
    assert subtract(-1, 1) == -2


def test_fibonacci():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(10) == 55
    assert fibonacci(50) == 12586269025


def test_is_even():
    assert is_even(0) == True
    assert is_even(-2) == True
    assert is_even(1) == False
    assert is_even(-3) == False


def test_divide_normal():
    assert divide(10, 2) == 5
    assert divide(7, 2) == 3.5


def test_divide_by_zero():
    with pytest.raises(ValueError, match="cannot divide by zero"):
        divide(10, 0)
