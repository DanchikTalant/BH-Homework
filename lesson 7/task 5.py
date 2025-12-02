my_list = ['qwertyu','asdfggh','zxcvbnm','yuiop[]','hjklasd','mnbvnbv']

for i, element in enumerate(my_list, start=1):
    print(f"{i} - {element} - {element[i-1]}")