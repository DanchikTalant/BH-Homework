def sum_range(a, b):
    if a == b:
        return a
    # Cуммируем текущее a с суммой оставшегося диапазона
    else:
        return a + sum_range(a + 1, b)

print(sum_range(3, 5))
print(sum_range(5, 9))