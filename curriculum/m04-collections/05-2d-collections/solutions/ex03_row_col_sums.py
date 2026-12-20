"""Exercise 3 · Row and column totals"""


def totals(matrix):
    row_sums = [sum(row) for row in matrix]
    col_sums = [sum(col) for col in zip(*matrix)]
    return row_sums, col_sums
