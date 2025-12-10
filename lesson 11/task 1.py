class Phone:
    def __init__(self, brand: str, model: str, issue_year: int):
        """Инициализатор класса Phone"""
        self.brand = brand
        self.model = model
        self.issue_year = issue_year
    
    def receive_call(self, name: str) -> None:
        "Для приема звонка"
        print(f"{self.brand}-{self.model} - Звонит {name}")
    
    def get_info(self) -> tuple:
        "Для получения информации в виде кортежа"
        return (self.brand, self.model, self.issue_year)
    
    def __str__(self) -> str:
        "Строковое представление объекта"
        return f"Бренд: {self.brand}\nМодель: {self.model}\nГод выпуска: {self.issue_year}"


if __name__ == "__main__":
    # Создание объекта
    my_phone = Phone("Apple", "iPhone 15", 2023)
    
    # Вызов метода receive_call
    my_phone.receive_call("Паша")
    # Вывод: Apple-iPhone 15 - Звонит Паша
    
    # Использование метода get_info
    info = my_phone.get_info()
    print(f"\nИнформация в виде кортежа: {info}")
    # Вывод: Информация в виде кортежа: ('Apple', 'iPhone 15', 2023)
    
    # Использование метода __str__
    print(f"\n{my_phone}")
    # Вывод:
    # Бренд: Apple
    # Модель: iPhone 15
    # Год выпуска: 2023