import random

a = [
    [["x"], ["o"], ["x"]],
    [["o"], ["x"], ["x"]],
    [["x"], ["o"], ["o"]]
]
type_command = ["x", "o"]

def crosses_or_noughts():
    return random.choice(type_command)


def computer_place(board: list, command_computer: str):
    free_indexes: list[str] = []
    n = len(board)
    for y in range(n):
        for x in range(n):
            if board[y][x] is None:
                free_indexes.append(f"{y}-{x}")
    computer_coords = random.choice(free_indexes)

    y, x = map(int, computer_coords.split("-"))
    board[y][x] = command_computer
    return board

def player_place(board: list, command_player: str):
    coordinats = input("Введите сначала номер строки, потом номер столбца от 1 до 3 (пример: 1-2): ")
    y, x = map(int, coordinats.split("-"))
    if board[y-1][x-1]:
        print("Это поле уже занято, выберете другое")
        player_place(board, command_player)
    else:
        board[y-1][x-1] = command_player
        return board
    

def check_winner(board, command_player, command_computer):
    n = len(board)
    
    flat = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(board[i][j])
        flat.append(row)

    for i in range(n):
        if flat[i][0] != '' and all(flat[i][j] == flat[i][0] for j in range(n)):
            if flat[i][0] == command_player:
                return True
            elif flat[i][0] == command_computer:
                return False
    
    for j in range(n):
        if flat[0][j] != '' and all(flat[i][j] == flat[0][j] for i in range(n)):
            if flat[0][j] == command_player:
                return True
            elif flat[0][j] == command_computer:
                return False
    
    if flat[0][0] != '' and all(flat[i][i] == flat[0][0] for i in range(n)):
        if flat[0][0] == command_player:
            return True
        elif flat[0][0] == command_computer:
            return False
    
    if flat[0][n-1] != '' and all(flat[i][n-1-i] == flat[0][n-1] for i in range(n)):
        if flat[0][n-1] == command_player:
            return True
        elif flat[0][n-1] == command_computer:
            return False
    
    return None


def print_board(board):
    n = len(board)
    
    rows = []
    for i in range(n):
        row_items = []
        for j in range(n):
            cell = board[i][j]
            row_items.append(str(cell) if cell is not None else "-")
        rows.append(" " + " | ".join(row_items) + " ")
    
    separator = "\n" + "-" * (4 * n - 1) + "\n"
    
    print("Текущая доска:\n" + separator.join(rows))


def main(): 
    is_vin: bool = None
    command_player = crosses_or_noughts()
    command_computer = "o" if command_player == "x" else "x"
    board: list[list[str | None]] = [[None for j in range(3)] for i in range(3)]

    print(f"Вы игрете: {command_player}")

    if command_computer == "x":
        board = computer_place(board, command_computer)

    while True:
        print_board(board)
        board = player_place(board, command_player)
        is_vin = check_winner(board, command_player, command_computer)
        if not is_vin is None:
            break

        board = computer_place(board, command_computer)
        is_vin = check_winner(board, command_player, command_computer)
        if not is_vin is None:
            break

    
    print_board(board)

    if is_vin:
        print("Вы выйграли!")
    else:
        print("Вы приграли!")


if __name__ == "__main__":
    main()