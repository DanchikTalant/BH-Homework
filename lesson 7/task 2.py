phrase = input("Введите фразу минимум из 3 слов: ")

# Разделяем фразу на слова
words = phrase.split()

# Проверяем, что слов минимум 3
if len(words) < 3:
    print("Ошибка: нужно ввести минимум 3 слова!")
else:
    result_words = []
    
    # Обрабатываем каждое слово
    for word in words:
        new_word = ""
        
        # Обрабатываем каждую букву в слове
        for i in range(len(word)):
            letter = word[i]
            position = i + 1  # Позиция буквы в слове
            
            # Дублируем букву position раз
            new_word += letter * position
        
        result_words.append(new_word)
    
    # Объединяем обработанные слова в фразу
    result_phrase = " ".join(result_words)
    
    # Выводим результат
    print("Результат:", result_phrase)