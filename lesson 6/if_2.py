login = input("Введите логин: ")
password = input("Введите пароль: ")
age = int(input("Введите возраст: "))

# Проверка условий доступа
if (login == "admin" and password == "123456") or \
   (login == "vasya" and password == "vas123" and age < 60) or \
   (login == "guest" and age > 18):
    print("Доступ разрешен")
else:
    print("Доступ запрещен")