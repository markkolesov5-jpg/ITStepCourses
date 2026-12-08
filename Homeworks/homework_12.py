my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]
# Об'єднаний список
all_list = my_list + friend_list

print(f"Списки разом:{all_list}")
# Список без дублікатів
all_list_wd = list(dict.fromkeys(my_list + friend_list))

print(f"Списки разом:{all_list}")

# Товар який є в обох списках
dif_products = []

for item in my_list:
    if item in friend_list:
        dif_products.append(item)

print(f"Товар який є в обох списках:{dif_products}")

# Товари, які є у вашому списку, але відсутні у списку
# друга
my_list = ["хліб", "молоко", "сир", "яблука"]
friend_list = ["сир", "кава", "молоко", "цукор"]

only_mine = []

for item in my_list:
    if item not in friend_list:
        only_mine.append(item)

print(only_mine)
