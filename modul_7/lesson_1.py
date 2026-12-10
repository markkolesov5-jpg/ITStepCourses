# Завдання 1
# Напишіть функцію яка виводить на екран цитати(на
# трьох рядках з лапками)
# “Don't let the noise of others' opinions
# drown out your own inner voice.”
# Steve Job
# Використовуючи цю функцію виведіть цитати 3 рази


def print_quote():
    quote = """“Don't let the noise of others' opinions
drown out your own inner voice.”
Steve Job"""
    print(quote)


for _ in range(3):
    print_quote()

# Завдання 2
# Напишіть функцію, яка розраховує вартість доставки
# Параметри: вартість замовлення
# Логіка:
# ● якщо вартість замовлення більше 1000 грн –
# доставка безкоштовна
# ● якщо менше – доставка 80 грн
# Результат: число, вартість доставки


def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80

    return result


delivery = calculate_delivery(1500)
print(delivery)

# Завдання 3
# Напишіть функцію, яка просить користувача ввести
# додатнє число(вік, вартість тощо). Якщо користувач
# вводить від’ємне число, то продовжувати запитувати
# Параметри: текст підказки(можете використати його у
# функції input)
# Результат: число, додатнє число, яке ввів користувач


def get_positive_number(prompt):
    while True:
        number = int(input(prompt))
        if number > 0:
            return number
        print("Число має бути додатним. Спробуйте ще раз.")


age = get_positive_number("Введіть ваш вік: ")
print("Ваш вік:", age)

# Завдання 4
# Використовуючи функції з завдання 2 та завдання 3,
# напишіть таку програму
# Користувач вводить вартість замовлення(якщо число
# від’ємне, то запитати ще раз)
# Виведіть ціну доставки та загальну ціну до сплати


def get_positive_number(prompt):
    while True:
        number = float(input(prompt))
        if number > 0:
            return number
        print("Число має бути додатним. Спробуйте ще раз.")


def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80
    return result


order_price = get_positive_number("Введіть вартість замовлення: ")
delivery_price = calculate_delivery(order_price)
total_price = order_price + delivery_price

print("Ціна доставки:", delivery_price)
print("Загальна ціна до сплати:", total_price)
