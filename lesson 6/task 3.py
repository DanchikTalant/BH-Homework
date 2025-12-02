d = {'one': 11, 'two': 22, 'hello': 'python', True: False}

my_list = list(d.keys())

for i in range(len(my_list)):
    print(i, ":", my_list[i])

num = int(input("Введите номер: "))

element = my_list[num]
del d[element]

print("Новый словарь:", d)