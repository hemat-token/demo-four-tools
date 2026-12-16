"""Tests for calculator module."""

import pytest
from demo_four_tools.calculator import add, multiply, Calculator


class TestAdd:
    def test_add_positive(self):
        assert add(2, 3) == 5

    def test_add_negative(self):
        assert add(-1, -2) == -3

    def test_add_float(self):
        assert add(1.5, 2.5) == 4.0


class TestMultiply:
    def test_multiply_positive(self):
        assert multiply(3, 4) == 12

    def test_multiply_by_zero(self):
        assert multiply(5, 0) == 0

    def test_multiply_float(self):
        assert multiply(2.5, 2) == 5.0


class TestCalculator:
    def test_initial_value(self):
        calc = Calculator(10)
        assert calc.value == 10

    def test_add(self):
        calc = Calculator(5)
        assert calc.add(3) == 8
        assert calc.value == 8

    def test_multiply(self):
        calc = Calculator(4)
        assert calc.multiply(3) == 12
        assert calc.value == 12

    def test_reset(self):
        calc = Calculator(7)
        prev = calc.reset()
        assert prev == 7
        assert calc.value == 0.0

    def test_chained_operations(self):
        calc = Calculator(2)
        calc.add(3)      # 5
        calc.multiply(4) # 20
        assert calc.value == 20