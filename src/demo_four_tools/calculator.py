"""Simple calculator module — demonstrates function declarations for projdoc call map."""


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


class Calculator:
    """A simple calculator class with memory."""

    def __init__(self, initial: float = 0.0):
        self.value = initial

    def add(self, x: float) -> float:
        """Add x to the current value."""
        self.value = add(self.value, x)
        return self.value

    def multiply(self, x: float) -> float:
        """Multiply the current value by x."""
        self.value = multiply(self.value, x)
        return self.value

    def reset(self) -> float:
        """Reset to zero and return previous value."""
        prev = self.value
        self.value = 0.0
        return prev


def main() -> None:
    """Demo entry point."""
    calc = Calculator(10)
    print(f"Start: {calc.value}")
    calc.add(5)
    print(f"After add(5): {calc.value}")
    calc.multiply(2)
    print(f"After multiply(2): {calc.value}")


if __name__ == "__main__":
    main()