my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Создаем 3 копии списка
list1 = my_list.copy()
list2 = my_list.copy()
list3 = my_list.copy()

# 1. Возвести каждый элемент во 2-ю степень
result1 = list(map(lambda x: x ** 2, list1))

# 2. Прибавить 3 к каждому элементу, значение которого является четным
result2 = list(map(lambda x: x + 3 if x % 2 == 0 else x, list2))

# 3. Элементы: четные - умножить на 2, нечетные - умножить на 3
result3 = list(map(lambda x: x * 2 if x % 2 == 0 else x * 3, list3))

print("Исходный список:", my_list)
print("1. Квадраты элементов:", result1)
print("2. Четные +3:", result2)
print("3. Четные, нечетные:", result3)