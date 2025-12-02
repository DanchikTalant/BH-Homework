employees = [
    {'fio':'Викторович Александр',
     'pos':'Программист',
     'year':1985,
     'skills':['Python'],
     'kids':[{'name':'Маша','year':2009}]},

    {'fio':'Скавыш Степан',
     'pos':'Менеджер',
     'year':1985,
     'skills':['SQL'],
     'kids':[{'name':'Дима','year':2004}]},

    {'fio':'Сушко Павел',
     'pos':'Дизайнер',
     'year':1992,
     'skills':['Django'],
     'kids':[]}
]

# Поиск
n = input("ФИО: ")
for e in employees:
    if e['fio'] == n:
        print(f"{e['fio']}, {e['pos']}, {e['year']}")
        print(f"Навыки: {','.join(e['skills'])}")
        for k in e['kids']: print(f"Ребенок: {k['name']}, {k['year']}")

# Добавление
if input("Добавить? (да/нет): ") == 'да':
    e = {
        'fio': input("ФИО: "),
        'pos': input("Должность: "),
        'year': int(input("Год: ")),
        'skills': input("Навыки: ").split(','),
        'kids': []
    }
    
    # Вывод всех
    for emp in employees: print(emp)