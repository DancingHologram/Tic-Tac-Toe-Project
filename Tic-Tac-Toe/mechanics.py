#!usr/bin/env python3

#Game mechanics module for Tic-Tac-Toe
#Contains all game logic functions

import random
from constants import BOARD_SIZE

# Global board state
board = [["" for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]

def reset_board():
    #Reset the game board to empty state
    global board
    board = [["" for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]

def check_win(player):
    # Check if the given player has won the game.
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True
    
    # Check columns
    for col in range(BOARD_SIZE):
        if all(board[row][col] == player for row in range(BOARD_SIZE)):
            return True
    
    # Check diagonals
    if all(board[i][i] == player for i in range(BOARD_SIZE)):
        return True
    if all(board[i][BOARD_SIZE - 1 - i] == player for i in range(BOARD_SIZE)):
        return True
    
    return False

def check_tie():
    #Check if the game is a tie (board is full).
    return all(board[row][col] != "" for row in range(BOARD_SIZE) for col in range(BOARD_SIZE))

#Get the computer's next move using AI logic.
    #Strategy:
    #1. Check for winning move
    #2. Check for blocking move
    #3. Choose random move
def get_computer_move(player_symbol, computer_symbol):
    # Check for winning move
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if board[row][col] == "":
                board[row][col] = computer_symbol
                if check_win(computer_symbol):
                    board[row][col] = ""
                    return row, col
                board[row][col] = ""
    
    # Check for blocking move
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if board[row][col] == "":
                board[row][col] = player_symbol
                if check_win(player_symbol):
                    board[row][col] = computer_symbol
                    return row, col
                board[row][col] = ""
    
    # Choose random move
    empty_cells = [(row, col) for row in range(BOARD_SIZE) for col in range(BOARD_SIZE) if board[row][col] == ""]
    return random.choice(empty_cells)

def get_board():
    #Return the current game board
    return board

def set_board_cell(row, col, symbol):
    #Set a cell in the board
    board[row][col] = symbol
