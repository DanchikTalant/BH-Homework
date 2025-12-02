sum_grades = 0  # сумма оценок
count = 0       # количество оценок

print("Введите оценки ученика. Для завершения введите 0.")

# Цикл while для ввода оценок
while True:
    try:
        grade = float(input(f"Оценка #{count + 1}: "))
        
        if grade == 0:
            break  # выход из цикла при вводе 0
        
        sum_grades += grade
        count += 1
    except ValueError:
        print("Ошибка! Введите числовое значение.")

# Вычисление и вывод результата
if count > 0:
    average = sum_grades / count
    print(f"Средний балл ученика: {average:.2f}")
else:
    print("Не было введено ни одной оценки.")