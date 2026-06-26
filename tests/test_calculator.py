import math

import pytest

from src.calculator import (
    add,
    subtract,
    multiply,
    divide,
    power,
    sqrt,
    factorial,
    gcd,
    lcm,
)


class TestAdd:
    def test_positive_numbers(self):
        assert add(2, 3) == 5

    def test_negative_numbers(self):
        assert add(-1, -2) == -3

    def test_mixed_sign(self):
        assert add(-1, 3) == 2

    def test_zero(self):
        assert add(0, 0) == 0

    def test_floats(self):
        assert add(1.5, 2.5) == 4.0


class TestSubtract:
    def test_positive_result(self):
        assert subtract(5, 3) == 2

    def test_negative_result(self):
        assert subtract(3, 5) == -2

    def test_zero(self):
        assert subtract(5, 5) == 0


class TestMultiply:
    def test_positive(self):
        assert multiply(4, 3) == 12

    def test_by_zero(self):
        assert multiply(5, 0) == 0

    def test_negative(self):
        assert multiply(-3, 4) == -12


class TestDivide:
    def test_even_division(self):
        assert divide(10, 2) == 5.0

    def test_fractional(self):
        assert divide(7, 2) == 3.5

    def test_divide_by_zero(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)


class TestSqrt:
    def test_perfect_square(self):
        assert sqrt(9) == 3.0

    def test_zero(self):
        assert sqrt(0) == 0.0

    def test_non_perfect(self):
        assert sqrt(2) == pytest.approx(math.sqrt(2))

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            sqrt(-1)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_positive(self):
        assert factorial(5) == 120

    def test_one(self):
        assert factorial(1) == 1

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_float_raises(self):
        with pytest.raises(ValueError):
            factorial(3.5)


    def test_excessive_input_raises(self):
        with pytest.raises(ValueError, match="must not exceed"):
            factorial(1001)


class TestPower:
    def test_positive_exponent(self):
        assert power(2, 3) == 8

    def test_zero_exponent(self):
        assert power(5, 0) == 1

    def test_negative_exponent(self):
        assert power(2, -1) == 0.5

    def test_excessive_exponent_raises(self):
        with pytest.raises(ValueError, match="must not exceed"):
            power(2, 10001)

    def test_excessive_negative_exponent_raises(self):
        with pytest.raises(ValueError, match="must not exceed"):
            power(2, -10001)


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same(self):
        assert gcd(5, 5) == 5

    def test_with_zero(self):
        assert gcd(5, 0) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_with_zero(self):
        assert lcm(0, 5) == 0

    def test_same(self):
        assert lcm(5, 5) == 5
