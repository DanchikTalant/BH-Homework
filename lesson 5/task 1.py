# '''
# Дан произвольный список. Вывести на экран в обратном порядке. 
# Задачу решить 2мя способами. 
# '''

list = [1, 2, 3, 'a', 'b', 'c']

# С помощью среза

print("Способ 1 (срез):")
print(list[::-1])

# С помощью reverses

reversed_list = list.copy()
reversed_list.reverse()
print (reversed_list)