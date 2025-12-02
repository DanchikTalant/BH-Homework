birth_year = int(input("Введите ваш год рождения: "))

age = 2025 - birth_year

# Определяем характеристику
if age <= 0:
    category = "Еще не родился"
elif age <= 12:
    category = "Ребенок"
elif age <= 17:
    category = "Подросток"
elif age <= 25:
    category = "Юноша"
elif age <= 45:
    category = "В расцвете сил"
elif age <= 60:
    category = "Пожилой"
else:
    category = "Старик"

# Выводим результат
print(f"Ваш возраст: {age} лет")
print(f"Категория: {category}")