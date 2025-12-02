# first_last - если True: "Николаев И.С."
# если False: "И.С. Николаев"
def format_fio(fio_str, first_last=True):
    parts = fio_str.split()

    surname, name, patronymic = parts

 # Получаем первые буквы имени и отчества
    initials = f"{name[0]}.{patronymic[0]}."
    
    if first_last:
        return f"{surname} {initials}"
    else:
        return f"{initials} {surname}"

print("Введите ФИО:")
fio_input = input()

print("Выберите формат:")
print("1 - Фамилия И.О")
print("2 - И.О. Фамилия")

choice = input("1 или 2: ")

if choice == "1":
    result = format_fio(fio_input, True)
elif choice == "2":
    result = format_fio(fio_input, False)
else:
    result = "Ошибка: выберите 1 или 2"

print("Результат:", result)