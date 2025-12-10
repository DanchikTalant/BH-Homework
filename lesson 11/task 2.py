class Student:
    def __init__(self, surname, name, group):
        self.surname = surname
        self.name = name
        self.group = group
        self.grades = []
    
    def __repr__(self):
        return f"{self.surname} {self.name} ({self.group}): {self.average_grade():.1f}"
    
    def __eq__(self, other):
        return self.average_grade() == other.average_grade()
    
    def __lt__(self, other):
        return self.average_grade() < other.average_grade()
    
    def add_grade(self, *grades):
        for g in grades:
            if 1 <= g <= 10:
                self.grades.append(g)
    
    def average_grade(self):
        return sum(self.grades)/len(self.grades) if self.grades else 0


# Создание студентов
students = [
    Student("Сушко", "Павел", "Группа-221"),
    Student("Скавыш", "Степан", "Группа-222"),
    Student("Глушеченко", "Никита", "Группа-221"),
    Student("Пустоход", "Тимофей", "Группа-223"),
    Student("Цветинский", "Богдан", "Группа-222")
]

# Добавление оценок
grades_list = [(9,10,8,9,10), (7,8,6,7,8), (10,9,10,9,10), (8,7,9,8,7), (5,6,7,6,5)]
for student, grades in zip(students, grades_list):
    student.add_grade(*grades)

# Вывод результатов
print("По возрастанию:")
for s in sorted(students):
    print(s)

print("\nПо убыванию:")
for s in sorted(students, reverse=True):
    print(s)

print("\nСредний балл > 8:")
for s in (st for st in students if st.average_grade() > 8):
    print(s)