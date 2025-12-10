def counter(start):
    count = [start - 1]  # Список, чтобы можно было изменять значение
    
    def inner():
        count[0] += 1
        return count[0]
    
    return inner


c1 = counter(1)
c10 = counter(10)

print(c1())
print(c1())
print(c1())

print(c10())
print(c10())
print(c10())