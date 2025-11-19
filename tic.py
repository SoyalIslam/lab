def print_board(board):
    for row in [board[i*3:(i+1)*3] for i in range(3)]:
        print("| " + " | ".join(row) + " |")
def check_winner(board, player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  
        [0, 4, 8], [2, 4, 6]             
    ]
    for cond in win_conditions:
        if all(board[i] == player for i in cond):
            return True
    return False
def is_full(board):
    return all(cell != " " for cell in board)
def play_game():
    board = [" " for _ in range(9)]
    print("Welcome to Tic Tac Toe (2 Players)!")
    print_board(board)
    current_player = "X"  
    while True:
        move = int(input(f"Player {current_player}, enter your move (1-9): ")) - 1
        if board[move] == " ":
            board[move] = current_player
        else:
            print("Invalid move! Try again.")
            continue
        print_board(board)
        if check_winner(board, current_player):
            print(f"🎉 Player {current_player} Wins!")
            break
        if is_full(board):
            print("It's a Draw!")
            break
        current_player = "O" if current_player == "X" else "X"
play_game()