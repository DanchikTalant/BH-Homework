def factorial():
    n = 0
    result = 1
    
    while True:
        if n == 0:
            result = 1
        else:
            result *= n
        
        n += 1
        yield result


factorial_gen = factorial()

print(next(factorial_gen))
print(next(factorial_gen))
print(next(factorial_gen))
print(next(factorial_gen))
print(next(factorial_gen))
print(next(factorial_gen)) 