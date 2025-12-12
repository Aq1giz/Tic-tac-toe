import random

a = [
    ['   |   |   '],
    ['   |   |   '],
    ['   |   |   ']
]
type_command = ["x", "o"]

def crosses_or_noughts():
    return random.choice(type_command)


def computer_place(board: list, command_computer: str):
    free_indexes: list[str] = []
    for y in range(len(board)):
        for x in range(len(x)):
            if board[y][x] is None:
                free_indexes.append(f"{y}-{x}")
    computer_coords = random.choice(free_indexes)

    y, x = computer_coords.split("-")
    board[y][x] = command_computer
    return board

def player_place(board: list,command_player: str):
    coordinats = input("Введите сначала номер столбца, потом номер строки (пример: 1-2)")
    y, x = coordinats.split("-")
    if board[y][x]:
        print("Это поле уже занято, выберете другое")
        player_place(board, command_player)
    else:
        board[y][x] = command_player
        return board

def main(): 
    is_vin: bool = None
    command_player = crosses_or_noughts()
    command_computer = "o" if command_player == "x" else "x"
    board = [[None for j in range(3)] for i in range(3)]

    while is_vin is None:
        board = player_place(board, command_player, command_computer)
        board = computer_place(board)


if __name__ == "__main__":
    main()