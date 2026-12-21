"""Exercise 2 · Off by one

`window_sums(numbers, size)` adds up every run of `size` neighbours:

    window_sums([1, 2, 3, 4], 2)  -> [3, 5, 7]
    window_sums([1, 2, 3, 4], 4)  -> [10]
    window_sums([1, 2], 3)        -> []

It misses the last window. Print the range it loops over, fix it.
"""


def window_sums(numbers, size):
    sums = []
    for start in range(len(numbers) - size):
        sums.append(sum(numbers[start : start + size]))
    return sums
