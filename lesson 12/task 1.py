from abc import ABC, abstractmethod

class Animal(ABC):
    "Абстрактный класс Animal"
    
    def __init__(self, name: str) -> None:
        self.name = name
    
    @abstractmethod
    def says(self) -> str:
        "Абстрактный метод, должен быть реализован в дочерних классах"
        pass


class Cat(Animal):
    "Класс Cat, наследуется от Animal"
    
    def says(self) -> str:
        return f"{self.name} - кошка. Говорит МЯУ!"


class Dog(Animal):
    "Класс Dog, наследуется от Animal"
    
    def says(self) -> str:
        return f"{self.name} - собака. Говорит ГАВ!"


class Cow(Animal):
    "Класс Cow, наследуется от Animal"
    
    def says(self) -> str:
        return f"{self.name} - корова. Говорит МУ!"


# Пример использования
if __name__ == "__main__":
    animals = [
        Cat("Дым"),
        Dog("Никки"),
        Cow("Муму")
    ]
    
    for animal in animals:
        print(animal.says())