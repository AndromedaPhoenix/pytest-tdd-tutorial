import pytest
from src.calculator import Calculator

class TestCalculator:

    def test_add_two_positive_numbers(self):
        """Test adding two positive numbers."""
        calc = Calculator()
        result = calc.add(2, 3)
        assert result == 5

    def test_add_negative_numbers(self):
        """Test adding negative numbers."""
        calc = Calculator()
        result = calc.add(-2, -3)
        assert result == -5

    def test_subtract_numbers(self):
        """Test subtracting numbers."""
        calc = Calculator()
        result = calc.subtract(5, 3)
        assert result == 2

    def test_multiply_numbers(self):
        """Test multiplying numbers."""
        calc = Calculator()
        result = calc.multiply(4, 3)
        assert result == 12

    def test_divide_numbers(self):
        """Test dividing numbers."""
        calc = Calculator()
        result = calc.divide(10, 2)
        assert result == 5.0

    def test_divide_by_zero_raises_exception(self):
        """Test that dividing by zero raises an exception."""
        calc = Calculator()
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calc.divide(10, 0)