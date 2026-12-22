# Завдання 1
# Напишіть функцію яка виводить на екран елементи
# списку, кожен на окремому рядку та з невеликим
# відступом(4 пробіли). Перед елементами списку треба ще
# вивести певну фразу
# Якщо список порожній, то просто вивести фразу:
# Список порожній
# Параметри:
# ● list – сам список
# ● str – фраза на початку


def show_list(items, heading):
    if not items:
        print("Список порожній")
        return

    print(heading)
    for item in items:
        print(f"    {item}")


products = ["Молоко", "Хліб", "Яйця", "Сир"]
show_list(products, "Вміст кошика")

# Завдання 2
# Напишіть функцію, яка повертає список тих імен, які
# починаються на певну літеру
# Параметри:
# ● list – список всіх імен
# ● str – літера, може бути малою
# Результат: list – список імен, які починаються на
# потрібну літер


def find_names(names, letter):
    correct_names = []
    for name in names:
        if len(name) > 1 and name[1].lower() == letter.lower():
            correct_names.append(name)
    return correct_names


names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
filtered_names = find_names(names, "а")

print(filtered_names)


# Завдання 3
# Напишіть функцію яка видаляє певний елемент зі
# списку.
# Параметри:
# ● list – список елементів
# ● str – елемент для видалення
# Функція нічого не повертає, список повинен
# змінитися за межами функції,nnnn
def remove_item(items):
    target = input("Введіть, який предмет хочете видалити: ").strip()
    if target in items:
        items.remove(target)


# приклад використання
products = ["Молоко", "Хліб", "Яйця", "Сир", "Цукерка"]
remove_item(products)

print(products)
