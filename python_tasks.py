def calculate_circle_area(radius):
    """Задача 1: Вычисление площади круга"""
    if radius <= 0:
        raise ValueError("Радиус должен быть положительным числом")
    return 3.14159 * radius ** 2

def is_palindrome(text):
    """Задача 2: Проверка строки на палиндром"""
    text = str(text).lower().replace(" ", "")
    return text == text[::-1]

def fibonacci(n):
    """Задача 3: Числа Фибоначчи"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib_sequence = [0, 1]
    for i in range(2, n):
        fib_sequence.append(fib_sequence[i-1] + fib_sequence[i-2])
    return fib_sequence