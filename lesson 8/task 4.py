def format_currency(amount):
    try:
        num = float(amount)
        
        # Разделяем на рубли и копейки
        rub = int(abs(num))
        kop = int(round(abs(num) - rub, 2) * 100)
        
        # Форматируем рубли с пробелами
        rub_str = str(rub)
        parts = []
        
        # Разбиваем на группы по 3 цифры с конца
        for i in range(len(rub_str), 0, -3):
            start = i - 3 if i - 3 > 0 else 0
            parts.insert(0, rub_str[start:i])
        
        # Собираем результат
        result = " ".join(parts)
        if num < 0:
            result = "-" + result
        
        return result + "." + str(kop).zfill(2) + " руб."
        
    except:
        return "Ошибка: введите число"



# Получаем число от пользователя
user_input = input("Введите число: ")
    
# Форматируем и выводим результат
print(format_currency(user_input))