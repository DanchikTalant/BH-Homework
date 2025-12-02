# (operation) операция - 'area' для площади, 'perimeter' для периметра
def rectangle_calculation(side1, side2, operation):
    if operation == 'area':
        return side1 * side2
    elif operation == 'perimeter':
        return 2 * (side1 + side2)
    else:
        raise ValueError("Операция должна быть 'area' или 'perimeter'")
    
#   Ввод данных  
try:
    print("Введите размеры сторон прямоугольника:")
    a = float(input("Первая сторона: "))
    b = float(input("Вторая сторона: "))
    
    print("Что вы хотите вычислить?")
    print("1 - Площадь (area)")
    print("2 - Периметр (perimeter)")
    choice = input("Введите номер операции: ").strip()
    
    # Выбор
    if choice == '1':
        operation_type = 'area'
    elif choice == '2':
        operation_type = 'perimeter'
   
    
    # Вызов функции и вывод результата
    result = rectangle_calculation(a, b, operation_type)
    
    if operation_type == 'area':
        print(f"Площадь прямоугольника со сторонами {a} и {b} равна: {result}")
    else:
        print(f"Периметр прямоугольника со сторонами {a} и {b} равен: {result}")

except ValueError as e:
    print(f"Ошибка ввода: {e}")