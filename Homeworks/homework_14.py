# Завдання 1
# Напишіть гру «Wordy». Є загадане комп’ютером
# слово з 5-ти літер, здача користувача вгадати його.
# Користувач по черзі вводить свої варіанти відповіді
# після чого показується статистика:
# ● скільки літер правильні і стоять в правильному
# місці
# ● скільки літер правильні, але стоять в
# неправильному місці
# Гра продовжується поки користувач не вгадає слово,
# або не введе END(в цьому випадку показати загадане
# слово. Приклад вибору випадкового слова
import random

# список з варіантами слів
words = [
    "кавун",
    "слива",
    "лимон",
    "книга",
    "ручка",
    "екран",
]

# вибір випадкового слова зі списку
secret_word = random.choice(words)

attempts = 0

print("Гра «Wordy» розпочалась! Вгадай слово з 5 літер або введи END для виходу.")

while True:
    guess = input("Твій варіант: ").strip().lower()

    if guess == "end":
        print(f"Гру завершено. Загадане слово було: {secret_word}")
        break

    if len(guess) != 5 or not guess.isalpha():
        print("Введи коректне слово з 5 літер.")
        continue

    attempts += 1

    if guess == secret_word:
        print(f"Вітаю! Ти вгадав слово «{secret_word}» за {attempts} спроб(и).")
        break

    # 1. Рахуємо літери на правильному місці за індексом i
    exact_matches = 0
    remaining_secret = []
    remaining_guess = []

    for i in range(5):
        if secret_word[i] == guess[i]:
            exact_matches += 1
        else:
            remaining_secret.append(secret_word[i])
            remaining_guess.append(guess[i])

    # 2. Рахуємо правильні літери, які стоять на іншому місці
    wrong_place_matches = 0
    for letter in remaining_guess:
        if letter in remaining_secret:
            wrong_place_matches += 1
            remaining_secret.remove(letter)

    print(f"● Правильні літери на правильному місці: {exact_matches}")
    print(f"● Правильні літери, але на неправильному місці: {wrong_place_matches}")
