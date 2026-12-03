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
