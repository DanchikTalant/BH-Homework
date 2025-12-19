import re
import random
import string
from datetime import datetime, timedelta


class User:
    def __init__(self, name, login, password=None):
        # Проверка имени (только русские буквы)
        if not re.match(r'^[а-яА-ЯёЁ]+$', name):
            raise ValueError("Имя должно содержать только русские буквы")
        self.name = name
        
        # Проверка логина
        if not re.match(r'^[a-zA-Z0-9_]{6,}$', login):
            raise ValueError("Логин должен быть минимум 6 символов и содержать только латинские буквы, цифры и _")
        self.login = login
        
        # Установка пароля
        self.password = None
        if password:
            self.change_pass(password)
        else:
            self.change_pass()  # сгенерировать пароль
        
        # Начальные настройки
        self.is_blocked = False
        self.subscription_date = datetime.now() + timedelta(days=30)
        self.subscription_mode = "free"
    
    def change_pass(self, new_password=None):
        "Смена пароля"
        if new_password:
            # Проверка пароля
            if len(new_password) < 6:
                raise ValueError("Пароль должен быть состоять минимум из 6 символов")
            
            has_lower = any(c.islower() for c in new_password)
            has_upper = any(c.isupper() for c in new_password)
            has_digit = any(c.isdigit() for c in new_password)
            only_valid = re.match(r'^[a-zA-Z0-9]+$', new_password) is not None
            
            if not (has_lower and has_upper and has_digit and only_valid):
                raise ValueError("Пароль должен содержать строчную и заглавную латинские буквы и цифру")
            
            self.password = new_password
            print(f"Пароль для {self.login} изменен")
        else:
            # Генерация пароля
            while True:
                # Гарантируем наличие всех необходимых символов
                chars = [
                    random.choice(string.ascii_lowercase),
                    random.choice(string.ascii_uppercase),
                    random.choice(string.digits)
                ]
                
                # Добавляем еще 3 случайных символа
                chars += [random.choice(string.ascii_letters + string.digits) for _ in range(3)]
                random.shuffle(chars)
                password = ''.join(chars)
                
                # Проверка
                if (len(password) >= 6 and 
                    any(c.islower() for c in password) and
                    any(c.isupper() for c in password) and
                    any(c.isdigit() for c in password)):
                    self.password = password
                    print(f"Новый пароль для {self.login}: {password}")
                    break
    
    def bloc(self, block_status):
        "Блокировка/разблокировка"
        self.is_blocked = block_status
    
    def check_subscr(self, check_date=None):
        "Проверка подписки"
        if check_date is None:
            check_date = datetime.now()
        
        days_left = (self.subscription_date - check_date).days
        is_active = days_left > 0
        
        return is_active, self.subscription_mode, days_left
    
    def get_info(self):
        "Информация о пользователе"
        info = f"Пользователь: {self.name} ({self.login})\n"
        
        if self.is_blocked:
            info += "СТАТУС: ЗАБЛОКИРОВАН\n"
        
        is_active, mode, days = self.check_subscr()
        status = "активна" if is_active else "не активна"
        
        info += f"Подписка: {status}\n"
        info += f"Тип: {mode}\n"
        info += f"Дата окончания: {self.subscription_date.strftime('%d.%m.%Y')}\n"
        
        if is_active:
            info += f"Осталось дней: {days}"
        else:
            info += f"Просрочена на: {abs(days)} дней"
        
        return info
    
    def extend_subscription(self, days):
        "Продление подписки (становится платной)"
        self.subscription_date += timedelta(days=days)
        self.subscription_mode = "paid"


if __name__ == "__main__":
    print("--- Создание пользователя 1 ---")
    user1 = User("Паша", "pavel_123")  # Автоматическая генерация пароля
    print(user1.get_info())
    
    print("\n--- Создание пользователя 2 ---")
    user2 = User("Степан", "stepan_456", "Password6745")  # С указанием пароля
    print(user2.get_info())
    
    # Проверка подписки
    print("\n--- Проверка подписки ---")
    active, mode, days = user1.check_subscr()
    print(f"Активна: {active}, Тип: {mode}, Дней: {days}")
    
    # Продление подписки
    print("\n--- Продление подписки ---")
    user1.extend_subscription(60)
    print(user1.get_info())
    
    # Блокировка
    print("\n--- Блокировка ---")
    user1.bloc(True)
    print(user1.get_info())
    
    # Смена пароля
    print("\n--- Смена пароля ---")
    user1.change_pass("Randompass4578")