import math


def get_positive_integer():
    """Запрашивает у пользователя положительное целое число с валидацией."""
    while True:
        user_input = input("Введите положительное целое число: ")
        try:
            num = int(user_input)
            if num < 0:
                print("Ошибка: число должно быть положительным!")
            elif num == 0:
                print("Факториал 0 = 1")
                return 0
            else:
                return num
        except ValueError:
            print("Ошибка: введено нечисловое значение!")


def calculate_factorial(n):
    """Вычисляет факториал с использованием библиотеки math."""
    return math.factorial(n)


if __name__ == "__main__":
    number = get_positive_integer()
    result = calculate_factorial(number)
    print(f"Факториал числа {number} = {result}")
