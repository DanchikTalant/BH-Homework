number = input("Введите число: ")

# Создаем алфавит от a до z (26 букв)
alphabet = 'abcdefghijklmnopqrstuvwxyz'

# Проверяем, чтобы введенная строка состояла только из цифр
if not number.isdigit():
    print("Ошибка")
else:
    result = []
    
    # Преобразуем каждую цифру в букву
    for digit_char in number:
        digit = int(digit_char)  # Преобразуем символ цифры в число
        result.append(alphabet[digit])
    
    # Преобразуем список букв в строку
    result_str = ''.join(result)
    
    # Выводим результат
    print(f"Результат: {result_str}")