import random

# Допустимые варианты хода в нижнем регистре для удобного сравнения с вводом
CHOICES = ["камень", "ножницы", "бумага"]


class ScoreBoard:
    """Класс для учета, отображения и сохранения статистики игровой сессии."""

    def __init__(self, filename="scores.txt"):
        """
        Инициализирует счетчики побед, поражений и ничьих.

        Args:
            filename (str): Имя файла для сохранения итогов игры
        """
        self.user_score = 0
        self.computer_score = 0
        self.draws = 0
        self.filename = filename

    def update_score(self, winner):
        """
        Обновляет счет на основе исхода раунда.

        Args:
            winner (str): Код победителя ('user', 'computer' или 'draw')
        """
        if winner == "user":
            self.user_score += 1
        elif winner == "computer":
            self.computer_score += 1
        elif winner == "draw":
            self.draws += 1

    def display_score(self):
        """Выводит текущий счет игровой сессии в консоль."""
        print(
            f"Текущий счет -> Вы: {self.user_score} | "
            f"Компьютер: {self.computer_score} | Ничьи: {self.draws}"
        )

    def save_to_file(self):
        """Сохраняет итоговый счет в файл в режиме добавления, чтобы не перезаписывать прошлые игры."""
        with open(self.filename, "a", encoding="utf-8") as file:
            file.write(
                f"Игрок: {self.user_score}, "
                f"Компьютер: {self.computer_score}, "
                f"Ничьи: {self.draws}\n"
            )
        print(f"Результаты сохранены в файл {self.filename}.")


def get_computer_choice():
    """
    Генерирует случайный ход компьютера.

    Returns:
        str: Один из допустимых вариантов ('камень', 'ножницы', 'бумага')
    """
    return random.choice(CHOICES)


def get_user_choice():
    """
    Запрашивает выбор игрока до получения корректного значения или команды выхода.

    Returns:
        str | None: Выбор игрока в нижнем регистре или None при вводе 'выход'
    """
    while True:
        # Приводим ввод к единому формату, чтобы избежать ошибок из-за пробелов или регистра
        user_input = (
            input("Выберите (камень, ножницы, бумага) или 'выход': ")
            .strip()
            .lower()
        )

        if user_input == "выход":
            return None
        if user_input in CHOICES:
            return user_input

        print("Ошибка: некорректный ввод. Попробуйте снова.\n")


def determine_winner(user_choice, computer_choice):
    """
    Определяет победителя раунда по классическим правилам.

    Args:
        user_choice (str): Ход игрока
        computer_choice (str): Ход компьютера

    Returns:
        str: 'draw' при ничьей, 'user' при победе игрока, 'computer' при победе компьютера
    """
    if user_choice == computer_choice:
        return "draw"

    # Словарь правил: ключ побеждает значение (упрощает проверку без громоздких if-elif)
    win_conditions = {
        "камень": "ножницы",
        "ножницы": "бумага",
        "бумага": "камень",
    }

    if win_conditions[user_choice] == computer_choice:
        return "user"
    return "computer"


def play_game():
    """Запускает основной игровой цикл до выхода пользователя."""
    print("=== Добро пожаловать в игру 'Камень, ножницы, бумага'! ===")
    scoreboard = ScoreBoard()

    while True:
        user_choice = get_user_choice()
        if user_choice is None:
            print("\n=== Игра завершена ===")
            scoreboard.display_score()
            scoreboard.save_to_file()
            print("Спасибо за игру! До встречи.")
            break

        computer_choice = get_computer_choice()
        print(f"Вы выбрали: {user_choice}")
        print(f"Компьютер выбрал: {computer_choice}")

        winner = determine_winner(user_choice, computer_choice)
        if winner == "draw":
            print("Результат: Ничья!")
        elif winner == "user":
            print("Результат: Вы победили!")
        else:
            print("Результат: Победил компьютер!")

        scoreboard.update_score(winner)
        scoreboard.display_score()
        print("-" * 40)


if __name__ == "__main__":
    play_game()
