def print_board(board):
    print()
    for i in range(3):
        row = board[i * 3:(i + 1) * 3]
        print(" " + " | ".join(row))
        if i < 2:
            print("---+---+---")
    print()


def winner(board):
    lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6),             # diagonals
    ]
    for a, b, c in lines:
        if board[a] == board[b] == board[c] and board[a] in ("X", "O"):
            return board[a]
    return None


def board_full(board):
    return all(cell in ("X", "O") for cell in board)


def main():
    board = [str(i) for i in range(1, 10)]
    current = "X"

    print("Tic-Tac-Toe")
    print("Players take turns. Enter a number 1-9 to place your mark.")

    while True:
        print_board(board)
        choice = input(f"Player {current}, choose a square (1-9): ").strip()

        if choice not in board:
            print("That square is taken or invalid. Try again.")
            continue

        board[int(choice) - 1] = current

        champ = winner(board)
        if champ:
            print_board(board)
            print(f"Player {champ} wins!")
            break

        if board_full(board):
            print_board(board)
            print("It's a draw.")
            break

        current = "O" if current == "X" else "X"


if __name__ == "__main__":
    main()