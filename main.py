import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Деление на ноль.")
    return a / b


def average(values):
    if not values:
        raise ValueError("Список пуст.")
    return sum(value / len(values) for value in values)


def parse_number(text):
    try:
        value = float(text)
    except ValueError:
        raise ValueError("Введите корректное число. Для дробей используйте точку, например 2.5.") from None
    if not math.isfinite(value):
        raise ValueError("Введите корректное число. Для дробей используйте точку, например 2.5.")
    return value


MENU = (
    "1. Сложение  2. Вычитание  3. Умножение\n"
    "4. Деление  5. Среднее 6. Помощь 0. Выход"
)
BINARY_OPERATIONS = {
    "1": add,
    "2": subtract,
    "3": multiply,
    "4": divide,
}


def read_operands():
    first = parse_number(input("Первое число: "))
    second = parse_number(input("Второе число: "))
    return first, second


def main():
    while True:
        print(MENU)
        choice = input("Пункт меню: ").strip()
        if choice == "0":
            print("Завершение работы калькулятора...")


            return
        if choice == "6":
            print("Справка: 1–4 — арифметические действия; 5 — среднее; 6 — справка; 0 — выход.")
            continue
        try:
            if choice in BINARY_OPERATIONS:
                result = BINARY_OPERATIONS[choice](*read_operands())
            elif choice == "5":
                tokens = input("Числа через пробел: ").split()
                result = average([parse_number(token) for token in tokens])
            else:
                print("Неизвестный пункт меню. Выберете от 0 до 6.")
                continue
        except ValueError as error:
            print(f"Ошибка: {error}")
        else:
            print(f"Результат: {result}")


if __name__ == "__main__":
    main()
