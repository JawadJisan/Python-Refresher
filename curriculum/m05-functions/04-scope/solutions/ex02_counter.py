"""Exercise 2 · A counter closure"""


def make_counter(start=0, step=1):
    count = start

    def advance():
        nonlocal count
        count += step
        return count

    return advance
