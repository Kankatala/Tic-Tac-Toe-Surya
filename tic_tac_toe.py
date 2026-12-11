"""A complete command-line Tic-Tac-Toe game for two players."""

board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "],
]


def display_board(board):
    """Display the board, numbering empty spaces from 1 to 9."""
    for row in range(3):
        cells = []
        for column in range(3):
            position = row * 3 + column + 1
            cells.append(board[row][column] if board[row][column] != " " else str(position))
        print(" | ".join(cells))
        if row < 2:
            print("--+---+--")


def get_player_names():
    """Ask for both players' names and return them."""
    player_one = input("Enter name for Player 1: ").strip()
    player_two = input("Enter name for Player 2: ").strip()
    return player_one or "Player 1", player_two or "Player 2"


def choose_symbol():
    """Ask Player 1 to choose X or O and return both symbols."""
    while True:
        choice = input("Player 1, choose X or O: ").strip().upper()
        if choice in ("X", "O"):
            return choice, "O" if choice == "X" else "X"
        print("Invalid choice. Please enter X or O.")


def get_move(board, symbol, name):
    """Ask for a valid move and place a symbol on the board."""
    while True:
        answer = input(f"{name} ({symbol}), choose a block from 1 to 9: ").strip()
        try:
            position = int(answer)
        except ValueError:
            print("Invalid input. Enter a number from 1 to 9.")
            continue

        if not 1 <= position <= 9:
            print("Invalid block. Choose a number from 1 to 9.")
            continue

        row = (position - 1) // 3
        column = (position - 1) % 3
        if board[row][column] != " ":
            print("That block is already occupied. Choose another.")
            continue

        board[row][column] = symbol
        return


def check_winner(board, symbol):
    """Return True when symbol has three in a row."""
    for row in board:
        if all(cell == symbol for cell in row):
            return True

    for column in range(3):
        if all(board[row][column] == symbol for row in range(3)):
            return True

    if all(board[index][index] == symbol for index in range(3)):
        return True

    if all(board[index][2 - index] == symbol for index in range(3)):
        return True

    return False


def is_draw(board):
    """Return True when the board is full and no moves remain."""
    return all(cell != " " for row in board for cell in row)


def play_round():
    """Play one complete round and return whether the players want to replay."""
    board[:] = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "],
    ]
    player_names = get_player_names()
    player_one_symbol, player_two_symbol = choose_symbol()
    symbols = [player_one_symbol, player_two_symbol]
    current_player = 0

    print("\nWelcome to Tic-Tac-Toe!")
    display_board(board)

    while True:
        symbol = symbols[current_player]
        name = player_names[current_player]
        get_move(board, symbol, name)
        print()
        display_board(board)

        if check_winner(board, symbol):
            print(f"\n{name} ({symbol}) wins!")
            break
        if is_draw(board):
            print("\nIt's a draw!")
            break

        current_player = 1 - current_player

    while True:
        replay = input("\nWould you like to play another round? (y/n): ").strip().lower()
        if replay in ("y", "yes"):
            return True
        if replay in ("n", "no"):
            return False
        print("Please enter y or n.")


def main():
    """Run Tic-Tac-Toe, allowing players to play multiple rounds."""
    print("Welcome to Tic-Tac-Toe!")
    while play_round():
        print()
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
