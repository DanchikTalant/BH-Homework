import math

def factorial_prod(n: int) -> int:
    if n < 0:
        raise ValueError("Факториал определен только для неотрицательных чисел")
    return math.prod(range(1, n + 1), start=1)