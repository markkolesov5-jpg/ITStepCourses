# Завдання 1
# Створіть список кольорів [“black”, “yellow”, “blue”]
# ● Виведіть усі кольори(через цикл)
# ● Виведіть кольори які починаються на b
# ● Виведіть кольори де більше літер
# ●кольори red, green, purple
# ● Зробіть усі слова в списку upper
# ● Видаліть blue
# ● Відсортуйте список в алфавітному порядку
# ● У списку що вийшов виведіть елементи у форматі:
# ○ 1. колір
# ○ 2. колір
colors = ["black", "yellow", "blue"]

# 1. Виведіть усі кольори (через цикл)
print("Усі кольори:")
for color in colors:
    print(color)

# 2. Виведіть кольори, які починаються на 'b'
print("\nПочинаються на 'b':")
for color in colors:
    if color.startswith("b"):
        print(color)

# 3. Виведіть кольори, де більше літер
print("\nБільше 5-ти літер:")
for color in colors:
    if len(color) > 5:
        print(color)

# 4. Добавте кольори red, green, purple (без extend)
colors.append("red")
colors.append("green")
colors.append("purple")

# 5. Зробіть усі слова в списку upper
for i in range(len(colors)):
    colors[i] = colors[i].upper()

# 6. Видаліть BLUE
if "BLUE" in colors:
    colors.remove("BLUE")

# 7. Відсортуйте список в алфавітному порядку
colors.sort()

# 8. Виведіть елементи у форматі "1. колір" (без enumerate)
print("\nФінальний список:")
number = 1
for color in colors:
    print(f"{number}. {color}")
    number += 1


# Завдання 2
# Користувач вводить слова через пропуск. Потрібно до
# кожного слова ** на початку та в кінці та вивести
# результат через кому.
# Приклад: **яблуко**, **груша**, **персик**
user_input = input("Введіть слова через пропуск: ").strip()

if user_input:
    words = user_input.split()
    formatted_words = [f"**{word}**" for word in words]
    result = ", ".join(formatted_words)
    print(result)
else:
    print("Ви не ввели жодного слова.")

# Завдання 3
# Є два списки:
# ● товари – ["хліб", "молоко", "сир", "яблука", "кава"]
# ● ціни – [20.5, 28.0, 120.0, 45.3, 89.9]
# Користувач вводить назву товару, якщо такого товару
# немає, повідомити про це.
# Якщо товари є, то отримати його індекс та вивести
# відповідну ціну.
# помилку в коді
products = ["хліб", "молоко", "сир", "яблука", "кава"]
prices = [20.5, 28.0, 120.0, 45.3, 89.9]

product = input("Введіть назву товару: ")

if product in products:
    index = products.index(product)
    price = prices[index]
    print(f"Ціна товару {product}: {price} грн")
else:
    print("Такого товару немає в списку.")
# Завдання 4
# На основі попереднього завдання створіть консольну
# програму магазину. Функціонал:
# ● додати товар до кошика
# ● видалити товар з кошика
# ● вивести загальну ціну
# ● очистити кошик
# ● додайте новий товар у магазин
# ● вихід
# Для цього створіть список counts де зберігатимуться
# кількості відповідних товарів у кошику
pproducts = ["хліб", "молоко", "сир", "яблука", "кава"]
prices = [20.5, 28.0, 120.0, 45.3, 89.9]
counts = [0] * len(products)

while True:
    print("\n--- МЕНЮ МАГАЗИНУ ---")
    print("1. Додати товар до кошика")
    print("2. Видалити товар з кошика")
    print("3. Вивести загальну ціну")
    print("4. Очистити кошик")
    print("5. Добавити новий товар у магазин")
    print("6. Вихід")

    choice = input("Оберіть дію (1-6): ").strip()

    if choice == "1":
        name = input("Назва товару для додавання: ").strip().lower()
        if name in products:
            idx = products.index(name)
            qty_text = input("Кількість: ").strip()
            if qty_text.isdigit():
                qty = int(qty_text)
                if qty > 0:
                    counts[idx] = counts[idx] + qty
                    print(
                        "Додано:",
                        qty,
                        "шт.",
                        products[idx],
                        "| У кошику:",
                        counts[idx],
                        "шт.",
                    )
                else:
                    print("Кількість має бути більшою за 0.")
            else:
                print("Введіть коректне ціле число.")
        else:
            print("Такого товару немає в магазині.")

    elif choice == "2":
        name = input("Назва товару для видалення з кошика: ").strip().lower()
        if name in products:
            idx = products.index(name)
            if counts[idx] == 0:
                print("Цього товару немає у кошику.")
            else:
                prompt_text = (
                    "Скільки видалити (у кошику " + str(counts[idx]) + " шт.): "
                )
                qty_text = input(prompt_text).strip()
                if qty_text.isdigit():
                    qty = int(qty_text)
                    if qty <= 0:
                        print("Кількість має бути більшою за 0.")
                    elif qty >= counts[idx]:
                        counts[idx] = 0
                        print("Товар повністю видалено з кошика.")
                    else:
                        counts[idx] = counts[idx] - qty
                        print(
                            "Видалено:",
                            qty,
                            "шт.",
                            "Залишилось у кошику:",
                            counts[idx],
                            "шт.",
                        )
                else:
                    print("Введіть коректне ціле число.")
        else:
            print("Такого товару немає в списку магазину.")

    elif choice == "3":
        total = 0.0
        has_items = False
        print("\n--- ВМІСТ КОШИКА ---")
        for i in range(len(products)):
            if counts[i] > 0:
                has_items = True
                item_sum = prices[i] * counts[i]
                total = total + item_sum
                print(
                    "-",
                    products[i],
                    ":",
                    counts[i],
                    "шт. x",
                    prices[i],
                    "=",
                    round(item_sum, 2),
                )
        if not has_items:
            print("Кошик порожній.")
        print("Загальна сума:", round(total, 2))

    elif choice == "4":
        counts = [0] * len(products)
        print("Кошик очищено.")

    elif choice == "5":
        new_name = input("Назва нового товару: ").strip().lower()
        if new_name == "":
            print("Назва не може бути порожньою.")
        elif new_name in products:
            print("Такий товар уже існує в магазині.")
        else:
            price_text = input("Ціна нового товару: ").strip().replace(",", ".")
            if price_text.replace(".", "", 1).isdigit():
                new_price = float(price_text)
                if new_price > 0:
                    products = products + [new_name]
                    prices = prices + [new_price]
                    counts = counts + [0]
                    print(
                        "Товар", new_name, "з ціною", new_price, "додано до магазину."
                    )
                else:
                    print("Ціна має бути більшою за 0.")
            else:
                print("Введіть коректне число для ціни.")

    elif choice == "6":
        print("Вихід із програми.")
        break

    else:
        print("Невірний вибір. Оберіть пункт від 1 до 6.")
