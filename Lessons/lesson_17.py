# Завдання 1
# Напишіть гру Хрестики Нулики


def get_board() -> list[list[str]]:
    return [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "],
    ]


def make_move(board: list[list[str]]) -> None:
    while True:
        row = int(input("Рядок (0-2): "))
        col = int(input("Стовпчик (0-2): "))

        if 0 <= row <= 2 and 0 <= col <= 2 and board[row][col] == " ":
            symbol = input("Символ (x або 0): ")
            if symbol in ("x", "0"):
                board[row][col] = symbol
                break
        else:
            print("Невірні координати або клітинка вже зайнята.")


board = get_board()
make_move(board)
print(board)
print(make_move)
