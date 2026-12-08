# Завдання 1
# Є список з іменами. Видаліть лишні пробіли і
# переведіть їх у формат “Прізвище Ім’я”

bad_names = [
    " іванов пЕТРО",
    "сидорЕНКО марія ",
    " Коваленко    АНДРІЙ",
    " мИХАЙЛЕНКО оЛЕНА   ",
]

corrected_names = []

for name in bad_names:
    words = name.split()
    fixed_words = []

    for word in words:
        fixed_word = word[0].upper() + word[1:].lower()
        fixed_words.append(fixed_word)

    corrected_names.append(" ".join(fixed_words))

print(corrected_names)

# Завдання 2
# Є список який потенційно містить номери
# банківських карток. Для кожного елемента списку:
# ● видаліть усі пробіли та дефіси
# ● якщо рядок складається не з цифр або містить не 16
# символів – видаліть
# ● створіть новий список куди добавте замасковані
# номери(лишаєте лише перші та останні 4 цифри а
# решту замінити на *, приклад 1234********7896
# Дивись сюди

cards = [
    "1234 5678 9012 7896",
    "1111-2222-3333-4444",
    "123456789012345",
    "1234abcd56789012",
    "  9876-5432 1098 7654  ",
]

masked_cards = []

for item in cards:
    cleaned = str(item).replace(" ", "").replace("-", "")

    if len(cleaned) != 16 or not cleaned.isdigit():
        continue

    masked = cleaned[:4] + "*" * 8 + cleaned[-4:]
    masked_cards.append(masked)

print(masked_cards)
