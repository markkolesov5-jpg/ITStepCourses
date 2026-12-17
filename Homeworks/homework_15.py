# Завдання 1
# Напишіть функцію, яка відображає наступний текст
# “Don't compare yourself with anyone in this world…
# if you do so, you are insulting yourself.”
# Bill Gates


def show_quote():
    print("“Don't compare yourself with anyone in this world…")
    print("if you do so, you are insulting yourself.”")
    print("                                   Bill Gates")


# Виклик функції
show_quote()

# Завдання 2
# Напишіть функцію, яка відображає пустий(лише межі)
# або заповнений квадрат.
# Параметри:
# ● int – довжина сторони
# ● str – символ для заповнення
# ● bool - логічна змінна(назвіть її is_full) чи квадрат має
# бути заповненим


def draw_square(size: int, symbol: str, is_full: bool) -> None:
    if size <= 0:
        return

    ch = symbol[0] if symbol else "*"

    for row in range(size):
        if is_full or row == 0 or row == size - 1:
            print(ch * size)
        else:
            if size == 1:
                print(ch)
            else:
                print(ch + " " * (size - 2) + ch)


draw_square(5, "#", True)
print()
draw_square(5, "#", False)


# Завдання 3
# У кав’ярні подають такі напої
# ● Еспресо – 60 грн
# ● Американо – 75 грн
# ● Капучино – 90 грн
# ● Латте – 100 грн
# Напишіть функцію, яка повертає вартість замовлення

MENU = {
    "Еспресо": 60,
    "Американо": 75,
    "Капучино": 90,
    "Латте": 100,
}


def show_menu() -> None:

    print("\n--- Меню кав'ярні ---")
    for name, price in MENU.items():
        print(f"• {name} – {price} грн")
    print("---------------------")


def calculate_order(cups: int, coffee_name: str) -> int:

    if cups <= 0:
        return 0

    normalized_name = coffee_name.strip().capitalize()
    price = MENU.get(normalized_name)
    if price is None:
        return 0

    return cups * price


def main() -> None:
    while True:
        print("\nОберіть дію:")
        print("1. показати меню")
        print("2. замовити каву")
        print("3. вихід")

        choice = input("Ваш вибір (1-3): ").strip()

        if choice == "1":
            show_menu()

        elif choice == "2":
            show_menu()
            coffee_name = input("Введіть назву кави: ").strip()
            cups_input = input("Введіть кількість чашок: ").strip()

            if not cups_input.isdigit():
                print("Помилка: кількість чашок має бути цілим додатним числом.")
                continue

            cups = int(cups_input)
            total = calculate_order(cups, coffee_name)

            if total > 0:
                print(f"Вартість замовлення: {total} грн")
            else:
                print(
                    "Не вдалося розрахувати замовлення. Перевірте назву напою та кіль"
                    "кість (більше 0)."
                )

        elif choice == "3":
            print("До зустрічі в кав'ярні!")
            break

        else:
            print("Невірний вибір. Введіть 1, 2 або 3.")


if __name__ == "__main__":
    main()
