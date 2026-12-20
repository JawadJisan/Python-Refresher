"""Exercise 1 · Sum of evens"""


def sum_evens(n):
    total = 0
    for i in range(0, n + 1, 2):
        total += i
    return total
    # One-liner: return sum(range(0, n + 1, 2))
