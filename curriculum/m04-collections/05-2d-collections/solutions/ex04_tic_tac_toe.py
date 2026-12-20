"""Exercise 4 · Tic-tac-toe winner"""


def winner(board):
    lines = []
    lines.extend(board)  # rows
    lines.extend(list(col) for col in zip(*board))  # columns
    lines.append([board[i][i] for i in range(3)])  # diagonal
    lines.append([board[i][2 - i] for i in range(3)])  # anti-diagonal
    for line in lines:
        if line[0] != " " and line.count(line[0]) == 3:
            return line[0]
    return None
