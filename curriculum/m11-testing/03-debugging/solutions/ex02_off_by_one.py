"""Exercise 2 · Off by one

The last window starts at len - size, and range() stops BEFORE its end,
so the end must be len - size + 1.
"""


def window_sums(numbers, size):
    sums = []
    for start in range(len(numbers) - size + 1):
        sums.append(sum(numbers[start : start + size]))
    return sums
