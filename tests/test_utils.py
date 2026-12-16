"""Tests for utils module."""

from demo_four_tools.utils import format_result, greet, is_even


def test_greet():
    assert greet("Alice") == "Hello, Alice! Welcome to the Four Tools demo."
    assert greet("Bob") == "Hello, Bob! Welcome to the Four Tools demo."


def test_format_result():
    assert format_result("add", 2, 3, 5) == "add(2, 3) = 5"
    assert format_result("multiply", 4, 5, 20) == "multiply(4, 5) = 20"


def test_is_even():
    assert is_even(2) is True
    assert is_even(4) is True
    assert is_even(0) is True
    assert is_even(1) is False
    assert is_even(3) is False
    assert is_even(-2) is True