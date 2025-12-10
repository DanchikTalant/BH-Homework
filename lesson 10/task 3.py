def check(s: str) -> bool:

    balance = 0
    
    for char in s:
        if char == '(':
            balance += 1
        elif char == ')':
            balance -= 1
            # Если баланс стал отрицательным, значит закрывающих скобок больше, чем открывающих
            if balance < 0:
                return False
    
    # В конце баланс должен быть равен 0
    return balance == 0


cases = [
    ("(()())", True),
    ("(()()()", False),
    ("(hello(2)ver()(33)python)", True),
    ("(hello(2()ver(33)python))", True),
    ("(hello(2()ver(33)python)", False),
]

# Проверка всех случаев
for test_str, expected in cases:
    result = check(test_str)
    print(f"check_parentheses('{test_str}') = {result} (expected: {expected})")
    assert result == expected, f"Test failed for: {test_str}"
