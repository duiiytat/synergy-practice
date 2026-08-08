import random
import json
import os
import time


def load_statistics():
    """Загружает статистику прошлых игр из файла."""
    stats_file = "game_statistics.json"
    if os.path.exists(stats_file):
        with open(stats_file, "r") as f:
            return json.load(f)
    return {"total_games": 0, "wins": 0, "losses": 0, "games": []}


def save_statistics(stats):
    """Сохраняет статистику прошлых игр в файл."""
    stats_file = "game_statistics.json"
    with open(stats_file, "w") as f:
        json.dump(stats, f, ensure_ascii=False)


def save_game_state(secret_number, max_attempts, current_attempt, remaining_range):
    """Сохраняет текущее состояние игры для возобновления."""
    state_file = "game_state.json"
    state = {
        "secret_number": secret_number,
        "max_attempts": max_attempts,
        "current_attempt": current_attempt,
        "remaining_range": remaining_range,
    }
    with open(state_file, "w") as f:
        json.dump(state, f, ensure_ascii=False)
    print("Состояние игры сохранено.")


def load_game_state():
    """Загружает сохранённое состояние игры."""
    state_file = "game_state.json"
    if os.path.exists(state_file):
        with open(state_file, "r") as f:
            state = json.load(f)
        print("Загружено сохранённое состояние игры.")
        return state
    return None


def show_hint(secret_number, attempt, max_attempts):
    """Выдаёт подсказку — сужает диапазон после определённого количества попыток."""
    if attempt >= max_attempts // 2:
        diff = abs(secret_number - 50)
        low = max(1, 50 - diff)
        high = min(100, 50 + diff)
        print(f"Подсказка: число находится в диапазоне от {low} до {high}.")


def guess_the_number(max_number=100, max_attempts=7, difficulty="normal"):
    """
    Игра 'Угадай число' с расширенными возможностями.

    Параметры:
        max_number — верхняя граница диапазона (по умолчанию 100)
        max_attempts — максимальное количество попыток (по умолчанию 7)
        difficulty — уровень сложности: 'easy', 'normal', 'hard'
    """
    if difficulty == "easy":
        max_attempts = 10
    elif difficulty == "hard":
        max_attempts = 4

    # Проверяем, есть ли сохранённое состояние
    saved_state = load_game_state()
    if saved_state:
        secret_number = saved_state["secret_number"]
        max_attempts = saved_state["max_attempts"]
        current_attempt = saved_state["current_attempt"]
        print(f"Продолжение игры: загаданное число от 1 до {max_number}, "
              f"осталось попыток: {max_attempts - current_attempt + 1}.")
    else:
        secret_number = random.randint(1, max_number)
        current_attempt = 0

    print(f"Добро пожаловать в игру 'Угадай число'!")
    print(f"Я выбрал число от 1 до {max_number}. "
          f"У вас есть {max_attempts} попыток. "
          f"Сложность: {difficulty}.")

    for attempt in range(1, max_attempts + 1):
        current_attempt = attempt
        try:
            guess = int(input(f"Попытка {attempt}: Ваше число: "))
            if guess < secret_number:
                print("Слишком маленькое!")
            elif guess > secret_number:
                print("Слишком большое!")
            else:
                elapsed = time.time() - game_start_time
                print(f"Поздравляю! Вы угадали число {secret_number} за {attempt} попыток! "
                      f"Время: {elapsed:.1f} сек.")

                # Сохраняем статистику
                stats = load_statistics()
                stats["total_games"] += 1
                stats["wins"] += 1
                stats["games"].append({
                    "result": "win",
                    "attempts": attempt,
                    "time": round(elapsed, 2),
                    "max_number": max_number,
                    "difficulty": difficulty,
                })
                if len(stats["games"]) > 50:
                    stats["games"] = stats["games"][-50:]
                save_statistics(stats)

                # Очищаем сохранённое состояние
                if os.path.exists("game_state.json"):
                    os.remove("game_state.json")
                return
            show_hint(secret_number, attempt, max_attempts)
        except ValueError:
            print("Ошибка: введите целое число!")

    elapsed = time.time() - game_start_time
    print(f"Вы исчерпали все попытки. Загаданное число было: {secret_number}. "
          f"Время: {elapsed:.1f} сек.")

    # Сохраняем статистику проигрыша
    stats = load_statistics()
    stats["total_games"] += 1
    stats["losses"] += 1
    stats["games"].append({
        "result": "loss",
        "attempts": max_attempts,
        "time": round(elapsed, 2),
        "max_number": max_number,
        "difficulty": difficulty,
    })
    if len(stats["games"]) > 50:
        stats["games"] = stats["games"][-50:]
    save_statistics(stats)

    # Сохраняем состояние для возобновления
    save_game_state(secret_number, max_attempts, current_attempt, (1, max_number))


def show_statistics():
    """Отображает статистику прошлых игр."""
    stats = load_statistics()
    print("\n=== Статистика игр ===")
    print(f"Всего игр: {stats['total_games']}")
    print(f"Побед: {stats['wins']}")
    print(f"Проигрышей: {stats['losses']}")
    if stats["games"]:
        print("\nПоследние игры:")
        for game in stats["games"][-10:]:
            print(f"  {game['result']} — {game['attempts']} попыток, "
                  f"время: {game['time']} сек., "
                  f"диапазон: 1-{game['max_number']}, "
                  f"сложность: {game['difficulty']}")


if __name__ == "__main__":
    game_start_time = time.time()

    print("Добро пожаловать в игру 'Угадай число'!")
    print("Доступные команды:")
    print("  play — начать новую игру")
    print("  stats — показать статистику")
    print("  resume — продолжить сохранённую игру")
    print("  quit — выйти")

    while True:
        command = input("\nВведите команду: ").strip().lower()
        if command == "quit":
            print("Спасибо за игру!")
            break
        elif command == "stats":
            show_statistics()
        elif command == "resume":
            saved_state = load_game_state()
            if saved_state:
                max_number = 100
                secret_number = saved_state["secret_number"]
                max_attempts = saved_state["max_attempts"]
                print(f"Продолжение игры: загаданное число от 1 до {max_number}, "
                      f"осталось попыток: {max_attempts - saved_state['current_attempt'] + 1}.")
                for attempt in range(saved_state["current_attempt"] + 1, max_attempts + 1):
                    try:
                        guess = int(input(f"Попытка {attempt}: Ваше число: "))
                        if guess < secret_number:
                            print("Слишком маленькое!")
                        elif guess > secret_number:
                            print("Слишком большое!")
                        else:
                            elapsed = time.time() - game_start_time
                            print(f"Поздравляю! Вы угадали число {secret_number} за {attempt} попыток!")
                            stats = load_statistics()
                            stats["total_games"] += 1
                            stats["wins"] += 1
                            stats["games"].append({
                                "result": "win",
                                "attempts": attempt,
                                "time": round(elapsed, 2),
                                "max_number": max_number,
                                "difficulty": "normal",
                            })
                            save_statistics(stats)
                            if os.path.exists("game_state.json"):
                                os.remove("game_state.json")
                            break
                    except ValueError:
                        print("Ошибка: введите целое число!")
                else:
                    print(f"Вы исчерпали все попытки. Загаданное число было: {secret_number}.")
                    stats = load_statistics()
                    stats["total_games"] += 1
                    stats["losses"] += 1
                    save_statistics(stats)
                    if os.path.exists("game_state.json"):
                        os.remove("game_state.json")
            else:
                print("Нет сохранённой игры для продолжения.")
        elif command == "play":
            print("\nВыберите сложность (easy/normal/hard):")
            difficulty = input("Сложность: ").strip().lower()
            if difficulty not in ("easy", "normal", "hard"):
                difficulty = "normal"
            print("\nВыберите максимальное число (100/500/1000):")
            max_num = input("Максимум: ").strip()
            try:
                max_number = int(max_num)
                if max_number < 1:
                    max_number = 100
            except ValueError:
                max_number = 100
            game_start_time = time.time()
            guess_the_number(max_number=max_number, max_attempts=7, difficulty=difficulty)
        else:
            print("Неизвестная команда.")
