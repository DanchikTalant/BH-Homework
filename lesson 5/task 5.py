# '''
# Дан список
# ['samsung', 'lg', 'xerox', 'bosch']
# Удалить элемент с именем 'xerox'
# Добавить элемент на 2 место 'indesit'

# '''

my_list = ['samsung', 'lg', 'xerox', 'bosch']

# Удаляем элемент xerox
my_list.remove('xerox')
print (f"Список после удаления элемента 'xerox':", my_list)

# Добавляем элемент indesit на 2 место
my_list.insert(1, 'indesit')
print (f"Список после добавления элемента 'indesit':", my_list)