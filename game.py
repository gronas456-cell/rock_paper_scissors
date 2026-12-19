import random

CHOICES = ["камень", "ножницы", "бумага"]

class ScoreBoard:
    def __init__(self, filename="scores.txt"):
        self.user_score = 0
        self.computer_score = 0
        self.draws = 0
        self.filename = filename

    def update_score(self, winner):
        if winner == "user":
            self.user_score += 1
        elif winner == "computer":
            self.computer_score += 1
        elif winner == "draw":
            self.draws += 1

    def display_score(self):
        print(f"Текущий счет -> Вы: {self.user_score} | Компьютер: {self.computer_score} | Ничьи: {self.draws}")

    def save_to_file(self):
        with open(self.filename, "a", encoding="utf-8") as file:
            file.write(f"Игрок: {self.user_score}, Компьютер: {self.computer_score}, Ничьи: {self.draws}\n")
        print(f"Результаты сохранены в файл {self.filename}.")

def get_computer_choice():
    return random.choice(CHOICES)

def get_user_choice():
    while True:
        user_input = input("Выберите (камень, ножницы, бумага) или 'выход': ").strip().lower()
        if user_input == "выход":
            return None
        if user_input in CHOICES:
            return user_input
        print("Ошибка: некорректный ввод. Попробуйте снова.\n")

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "draw"
    win_conditions = {"камень": "ножницы", "ножницы": "бумага", "бумага": "камень"}
    return "user" if win_conditions[user_choice] == computer_choice else "computer"

def play_game():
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
