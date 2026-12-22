# Видалення знаків пунктуації з рядка: ,.?!;:
def delete_punctuation(text: str) -> str:
    punctuation = " ,.?!;:"
    return "".join(ch for ch in text if ch not in punctuation)


# Підрахунок кількості голосних у рядку
def canculate_vowels(text: str, include_y: bool = False) -> str:
    vowels = "aeiouAEIOU"
    if include_y:
        vowels += "yY"
    return sum(1 for ch in text if ch in vowels)


# Перевірка на наявність палідрому
def is_palindrome(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


# Перевірка
if __name__ == "__main__":
    functions = ["is_palindrome", "canculate_vowels", "delete_punctuation"]
    print(f"Доступні функцій:{functions}")
    word = input("Введіть рядок:")
    function = input("Оберіть функцій:")

    if function in functions:
        result = functions[function](word)
        print("Результат:", result)
    else:
        print("Такої функції немає.")
