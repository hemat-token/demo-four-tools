"""Demo Four Tools — a showcase of projdoc, source-navigator, runbook-tool, and reposkel."""

from .calculator import Calculator, add, multiply
from .utils import format_result, greet

__all__ = ["Calculator", "add", "format_result", "greet", "multiply"]
__version__ = "0.1.0"