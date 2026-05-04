from functools import lru_cache


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    """除法运算，除数为零时抛出 ValueError。"""
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def is_even(n):
    """判断一个数是否为偶数（包括 0 和负偶数）。"""
    return n % 2 == 0


@lru_cache(maxsize=None)
def fibonacci(n):
    """计算斐波那契数列第 n 项，使用记忆化优化性能。"""
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
