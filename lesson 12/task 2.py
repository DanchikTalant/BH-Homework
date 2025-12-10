from datetime import datetime

class BookCard:
    def __init__(self, author: str, title: str, year: int):
        self.author = author
        self.title = title
        self.year = year
    
    # Методы сравнения для сортировки по году
    def __lt__(self, other): return self.__year < other.__year
    def __le__(self, other): return self.__year <= other.__year
    def __eq__(self, other): return self.__year == other.__year
    def __ne__(self, other): return not self == other
    def __gt__(self, other): return self.__year > other.__year
    def __ge__(self, other): return self.__year >= other.__year
    
    @property
    def author(self): return self.__author
    
    @author.setter
    def author(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Автор должен быть непустой строкой")
        self.__author = value.strip()
    
    @property
    def title(self): return self.__title
    
    @title.setter
    def title(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Название должно быть непустой строкой")
        self.__title = value.strip()
    
    @property
    def year(self): return self.__year
    
    @year.setter
    def year(self, value):
        if not isinstance(value, int):
            raise ValueError("Год должен быть целым числом")
        if value <= 0 or value > datetime.now().year:
            raise ValueError(f"Год должен быть положительным и не больше текущего")
        self.__year = value
    
    def __repr__(self):
        return f"BookCard('{self.author}', '{self.title}', {self.year})"


if __name__ == "__main__":
    books = [
        BookCard("Франц Кафка", "Превращение", 1912),
        BookCard("Роберт Чемберс", "Король в жёлтом", 1895),
        BookCard("Джозеф Хеллер", "Уловка-22", 1904)
    ]
    
    print("Отсортировано по году:")
    for book in sorted(books):
        print(f"  {book}")