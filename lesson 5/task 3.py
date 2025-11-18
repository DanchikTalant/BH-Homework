# '''
# Дан произвольный список из 5 элементов. 
#      - Поменять местами 1ый и последний элемент
#      - удалить и вывести на печать третий элемент
# '''

user_input = input("Введите 5 элементов через запятую: ")
my_list = user_input.split(",")[:5]
print ("Произвольный список: ", my_list)

# Замена местами первый и последний элемент
first_element = my_list[0]
last_element = my_list[-1]

my_list[0] = last_element
my_list[-1] = first_element
print (f"Заменённый первый и последний элемент: ", my_list)

# Удалить и вывести на печать третий элемент

removed_element = my_list.pop(2)
print ("Удалённый третий элемент: ", removed_element)

