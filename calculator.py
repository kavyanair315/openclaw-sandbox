def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def divide(a, b):
    # BUG: 没处理 b=0
    return a / b


def is_even(n):
    # BUG: `and n > 0` 错误地把 0 和负偶数排除
    return n % 2 == 0 and n > 0


def fibonacci(n):
    # BUG: 朴素递归, n=35 就开始卡
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
