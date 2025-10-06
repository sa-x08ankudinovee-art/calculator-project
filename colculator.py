def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("������: ������� �����")

def add(a, b):
    return a + b
def power(a, b):
	return a ** b
def square_root(a):
	return a ** 0.5
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Деление на ноль - нет!!!!"

print("Улучшенный кальк")
print("Доступные операции: +, -, *, /")
bash

