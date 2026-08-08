import random

def guess_the_number():
    """Игра 'Угадай число' — пользователь угадывает число от 1 до 100."""
    secret_number = random.randint(1, 100)
    max_attempts = 7

    print("Добро пожаловать в игру 'Угадай число'!")
    print("Я выбрал число от 1 до 100. У вас есть 7 попыток.")

    for attempt in range(1, max_attempts + 1):
        try:
            guess = int(input(f"Попытка {attempt}: Ваше число: "))
            if guess < secret_number:
                print("Слишком маленькое!")
            elif guess > secret_number:
                print("Слишком большое!")
            else:
                print(f"Поздравляю! Вы угадали число {secret_number} за {attempt} попыток!")
                return
        except ValueError:
            print("Ошибка: введите целое число!")

    print(f"Вы исчерпали все попытки. Загаданное число было: {secret_number}")

if __name__ == "__main__":
    guess_the_number()
