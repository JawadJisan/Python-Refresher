"""Exercise 4 · Same value, different object

`count_matches(rows, target)` counts rows equal to target:

    count_matches([[1, 2], [3], [1, 2]], [1, 2])  -> 2

It returns 0. Print `row == target` and `row is target` for each row to
see why, then fix it. (`is` asks "the very same object?"; use it for None,
True and False only.)
"""


def count_matches(rows, target):
    count = 0
    for row in rows:
        if row is target:
            count += 1
    return count
