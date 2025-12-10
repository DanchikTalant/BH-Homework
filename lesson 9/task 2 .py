def factorial(n):

    if n < 0:
        raise ValueError("Факториал определен только для неотрицательных чисел")
    elif n == 0 or n == 1:
        return 1
    
    else:
        return n * factorial(n - 1)
