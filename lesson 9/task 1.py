def print_n():
    counter = 1

    while True:
        text = input("Введите текст:")
        if counter == 6:
            break
        print(f"{counter}. {text}")
        counter += 1
print_n()