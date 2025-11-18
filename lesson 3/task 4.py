number = int(input("Введите число: "))

thousands = number // 1000
hundreds = (number // 100) % 10
tens = (number // 10) % 10
units = number % 10

print(
    f"тысяч - {thousands}",
    f"сотни - {hundreds}",
    f"десятки - {tens}",
    f"единицы - {units}",
    sep="\n"
)