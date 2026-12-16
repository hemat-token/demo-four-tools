"""Utility functions for the demo."""


def greet(name: str) -> str:
    """Return a greeting for the given name."""
    return f"Hello, {name}! Welcome to the Four Tools demo."


def format_result(operation: str, a: float, b: float, result: float) -> str:
    """Format a calculation result as a string."""
    return f"{operation}({a}, {b}) = {result}"


def is_even(n: int) -> bool:
    """Check if a number is even."""
    return n % 2 == 0