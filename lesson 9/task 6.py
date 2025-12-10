temperatures = {"day1": 18, "day2": 22, "day3": 7, "day4": 11, "day5": 14}

# Сортировка по возрастанию температуры
sorted_tem = dict(sorted(temperatures.items(), key=lambda item: item[1]))
print("По возрастанию температуры:", sorted_tem)

# Сортировка по убыванию температуры
sorted_desc = dict(sorted(temperatures.items(), key=lambda item: item[1], reverse=True))
print("По убыванию температуры:", sorted_desc)