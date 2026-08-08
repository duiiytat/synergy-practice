import math
import json
import os
import unittest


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


def save_result(number, result, history_file="factorial_history.json"):
    """Сохраняет результат вычисления факториала в файл."""
    history = []
    if os.path.exists(history_file):
        with open(history_file, "r") as f:
            history = json.load(f)
    history.append({"number": number, "result": result})
    with open(history_file, "w") as f:
        json.dump(history, f, ensure_ascii=False)
    print(f"Результат сохранён в {history_file}")


def load_history():
    """Загружает историю вычислений факториала."""
    history_file = "factorial_history.json"
    if os.path.exists(history_file):
        with open(history_file, "r") as f:
            history = json.load(f)
        print("История вычислений:")
        for entry in history:
            print(f"  Факториал({entry['number']}) = {entry['result']}")
    else:
        print("История вычислений пуста.")


if __name__ == "__main__":
    number = get_positive_integer()
    result = calculate_factorial(number)
    print(f"Факториал числа {number} = {result}")
    save_result(number, result)

    choice = input("Показать историю вычислений? (да/нет): ").strip().lower()
    if choice == "да":
        load_history()
