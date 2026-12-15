
def display_board(board):
    """Display the Tic Tac Toe board."""
    print("\n")
    print("       |       |")
    print(f"   {board[0]}   |   {board[1]}   |   {board[2]}")
    print("_______|_______|_______")
    print("       |       |")
    print(f"   {board[3]}   |   {board[4]}   |   {board[5]}")
    print("_______|_______|_______")
    print("       |       |")
    print(f"   {board[6]}   |   {board[7]}   |   {board[8]}")
    print("       |       |")
    print("\n")


def check_winner(board, player):
    """Check whether a player has won."""

    winning_combinations = [
        (0, 1, 2),  # First row
        (3, 4, 5),  # Second row
        (6, 7, 8),  # Third row
        (0, 3, 6),  # First column
        (1, 4, 7),  # Second column
        (2, 5, 8),  # Third column
        (0, 4, 8),  # Main diagonal
        (2, 4, 6)   # Other diagonal
    ]

    for combination in winning_combinations:
        if all(board[position] == player
               for position in combination):
            return True

    return False


def play_game():
    """Run one complete game."""

    board = ["1", "2", "3",
             "4", "5", "6",
             "7", "8", "9"]

    current_player = "X"
    moves = 0

    print("\n===== TIC TAC TOE GAME =====")
    print("Player 1: X")
    print("Player 2: O")
    print("Choose a position between 1 and 9.")

    while moves < 9:
        display_board(board)

        try:
            position = int(
                input(f"Player {current_player}, enter position (1-9): ")
            )

            if position < 1 or position > 9:
                print("Invalid position! Choose between 1 and 9.")
                continue

            index = position - 1

            if board[index] in ["X", "O"]:
                print("This position is already occupied. Try again.")
                continue

            board[index] = current_player
            moves += 1

            if check_winner(board, current_player):
                display_board(board)
                print(f"Congratulations! Player {current_player} wins!")
                return

            current_player = "O" if current_player == "X" else "X"

        except ValueError:
            print("Invalid input! Please enter a number.")

    display_board(board)
    print("The game is a tie!")


def main():
    """Main function to restart or exit the game."""

    while True:
        play_game()

        choice = input(
            "\nDo you want to play again? (yes/no): "
        ).strip().lower()

        if choice not in ["yes", "y"]:
            print("\nThank you for playing Tic Tac Toe!")
            break


if __name__ == "__main__":
    main()
