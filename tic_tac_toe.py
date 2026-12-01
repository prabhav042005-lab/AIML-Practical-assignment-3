# AIML Practical Assignment 3
# Tic-Tac-Toe Game using Python

import random

def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("---------")

def check_winner(board, player):

    for row in board:
        if all(cell == player for cell in row):
            return True

    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2-i] == player for i in range(3)):
        return True

    return False

def is_draw(board):
    return all(cell != " " for row in board for cell in row)

def ai_move(board):
    empty = []

    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                empty.append((i, j))

    return random.choice(empty)

def play_game():

    board = [[" " for _ in range(3)] for _ in range(3)]

    print("Welcome to Tic-Tac-Toe!")
    print("You are X and AI is O")

    while True:

        print_board(board)

        # Human move
        try:
            row = int(input("Enter row (1-3): ")) - 1
            col = int(input("Enter column (1-3): ")) - 1

            if row not in range(3) or col not in range(3):
                print("Invalid position!")
                continue

            if board[row][col] != " ":
                print("Position already occupied!")
                continue

            board[row][col] = "X"

        except ValueError:
            print("Please enter valid numbers!")
            continue

        if check_winner(board, "X"):
            print_board(board)
            print("Congratulations! You won!")
            break

        if is_draw(board):
            print_board(board)
            print("Game Draw!")
            break

        # AI move
        print("AI is making a move...")

        row, col = ai_move(board)
        board[row][col] = "O"

        if check_winner(board, "O"):
            print_board(board)
            print("AI Wins!")
            break

        if is_draw(board):
            print_board(board)
            print("Game Draw!")
            break

play_game()