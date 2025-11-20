import pytest
from python_tasks import calculate_circle_area, is_palindrome, fibonacci

class TestCircleArea:
    """Тесты для вычисления площади круга"""
    
    @pytest.mark.parametrize("radius,expected", [
        (1, 3.14159),
        (2, 12.56636),
        (5, 78.53975),
        (10, 314.159)
    ])
    def test_positive_radius(self, radius, expected):
        """Тест с положительными радиусами"""
        assert calculate_circle_area(radius) == pytest.approx(expected, 0.001)
    
    @pytest.mark.parametrize("invalid_radius", [0, -1, -5])
    def test_invalid_radius(self, invalid_radius):
        """Тест с невалидными радиусами"""
        with pytest.raises(ValueError, match="Радиус должен быть положительным числом"):
            calculate_circle_area(invalid_radius)

class TestPalindrome:
    """Тесты для проверки палиндромов"""
    
    @pytest.mark.parametrize("text,expected", [
        ("радар", True),
        ("А роза упала на лапу Азора", True),
        ("hello", False),
        ("12321", True),
        ("12345", False),
        ("", True),  # пустая строка
        ("a", True),  # один символ
    ])
    def test_palindrome(self, text, expected):
        """Тест различных случаев палиндромов"""
        assert is_palindrome(text) == expected

class TestFibonacci:
    """Тесты для чисел Фибоначчи"""
    
    @pytest.mark.parametrize("n,expected", [
        (1, [0]),
        (2, [0, 1]),
        (5, [0, 1, 1, 2, 3]),
        (7, [0, 1, 1, 2, 3, 5, 8]),
        (10, [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])
    ])
    def test_fibonacci_sequence(self, n, expected):
        """Тест корректных последовательностей Фибоначчи"""
        assert fibonacci(n) == expected
    
    @pytest.mark.parametrize("n", [0, -1, -5])
    def test_fibonacci_invalid(self, n):
        """Тест невалидных входных данных"""
        assert fibonacci(n) == []