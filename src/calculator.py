import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


MAX_EXPONENT = 10000


def power(base, exponent):
    if abs(exponent) > MAX_EXPONENT:
        raise ValueError(
            f"Exponent magnitude must not exceed {MAX_EXPONENT}"
        )
    return base ** exponent


def sqrt(n):
    if n < 0:
        raise ValueError("Cannot compute square root of a negative number")
    return math.sqrt(n)


MAX_FACTORIAL_INPUT = 1000


def factorial(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("Factorial is only defined for non-negative integers")
    if n > MAX_FACTORIAL_INPUT:
        raise ValueError(
            f"Input must not exceed {MAX_FACTORIAL_INPUT} to prevent "
            "excessive resource consumption"
        )
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)
