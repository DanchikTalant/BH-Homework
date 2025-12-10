def fibonacci_generator(max_count):
    """Генератор последовательности Фибоначчи."""
    a, b = 0, 1
    for _ in range(max_count):
        yield a
        a, b = b, a + b

# Пример использования
if __name__ == "__main__":
    try:
        n = int(input("Введите количество чисел Фибоначчи: "))
        
        if n <= 0:
            print("Число должно быть положительным!")
        else:
            # Создаем и используем генератор
            fib_numbers = list(fibonacci_generator(n))
            print("Последовательность Фибоначчи:", fib_numbers)
            
            
    except ValueError:
        print("Ошибка! Введите целое число.")