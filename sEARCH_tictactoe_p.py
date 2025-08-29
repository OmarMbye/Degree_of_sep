"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    x_count = sum(row.count("X") for row in board)
    o_count = sum(row.count("O") for row in board)
    return "X" if x_count <= o_count else "O"



def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    possible_actions = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                possible_actions.add((i, j))
    return possible_actions


def result(board, action):
    i, j = action
    if board[i][j] != EMPTY:
        raise ValueError("Invalid move!")
    
    new_board = [row[:] for row in board]  # Create a deep copy
    new_board[i][j] = player(board)  # Apply move
    return new_board



def winner(board):
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != EMPTY:
            return row[0]
    
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != EMPTY:
            return board[0][col]
    
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != EMPTY:
        return board[0][0]
    
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != EMPTY:
        return board[0][2]
    
    return None



def terminal(board):
    return winner(board) is not None or all(cell != EMPTY for row in board for cell in row)



def utility(board):
    if winner(board) == "X":
        return 1
    elif winner(board) == "O":
        return -1
    return 0


def minimax(board):
    if terminal(board):  # If game is over, return no move
        return None

    if player(board) == "X":  # Maximizing for X
        best_value = float('-inf')
        best_move = None
        for action in actions(board):
            new_board = result(board, action)
            move_value = minimax_helper(new_board, False)  # X is maximizing, O is minimizing
            if move_value > best_value:
                best_value = move_value
                best_move = action
        return best_move
    else:  # Minimizing for O
        best_value = float('inf')
        best_move = None
        for action in actions(board):
            new_board = result(board, action)
            move_value = minimax_helper(new_board, True)  # X is maximizing, O is minimizing
            if move_value < best_value:
                best_value = move_value
                best_move = action
        return best_move

def minimax(board):
    if terminal(board):  # If game is over, return no move
        return None

    if player(board) == "X":  # Maximizing for X
        best_value = float('-inf')
        best_move = None
        for action in actions(board):
            new_board = result(board, action)
            move_value = minimax_helper(new_board, False)  # X is maximizing, O is minimizing
            if move_value > best_value:
                best_value = move_value
                best_move = action
        return best_move
    else:  # Minimizing for O
        best_value = float('inf')
        best_move = None
        for action in actions(board):
            new_board = result(board, action)
            move_value = minimax_helper(new_board, True)  # X is maximizing, O is minimizing
            if move_value < best_value:
                best_value = move_value
                best_move = action
        return best_move


def minimax_helper(board, is_maximizing):
    if terminal(board):  # If game is over, return its utility value
        return utility(board)

    if is_maximizing:  # X's turn (maximize score)
        best_value = float('-inf')
        for action in actions(board):
            new_board = result(board, action)
            move_value = minimax_helper(new_board, False)
            best_value = max(best_value, move_value)
        return best_value
    else:  # O's turn (minimize score)
        best_value = float('inf')
        for action in actions(board):
            new_board = result(board, action)
            move_value = minimax_helper(new_board, True)
            best_value = min(best_value, move_value)
        return best_value

