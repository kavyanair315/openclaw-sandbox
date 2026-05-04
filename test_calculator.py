from calculator import add, subtract, fibonacci, is_even


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5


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
