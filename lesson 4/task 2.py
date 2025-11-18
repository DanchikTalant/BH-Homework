# Программа должна запросить несколько цифр через пробел 
#     - выдать их общую сумму
#     - выдать максимальную цифру
#     - выдать среднее арифметическое


numbers_input = list(map(int, input('Введите несколько цифр через пробел: ').split()))

numbers = numbers_input

# Общая сумма 
numbers_sum = sum(numbers)
print (f'Общая сумма: {numbers_sum}')

# Максимальная цифра
max_number = max(numbers)
print (f'Максимальная цифра: {max_number}')
print (len(numbers_input))

# Cреднее арифметическое
average = numbers_sum / len(numbers)
print (f'Среднее арифметическое: {average}')