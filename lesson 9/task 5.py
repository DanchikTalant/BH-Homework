def print_recursive(lst, indent=0, symbol='--'):
    for item in lst:
        if isinstance(item, list):
            print_recursive(item, indent + 1, symbol)
        else:
            print(symbol * indent + str(item))
some_list2 = [1, [2, [[3], 4]], 5, [[[6, 7]]], 8, [[[[9, 10]], 11]], 12]
print_recursive(some_list2)