"""Exercise 3 · Closures in a loop

Write `make_multipliers(n)` that returns a list of n functions where the
i-th function multiplies its argument by i.

    fns = make_multipliers(3)
    [f(10) for f in fns] -> [0, 10, 20]

Careful: `lambda x: x * i` inside a loop captures the variable i, not its
value at that moment, so every function ends up using the last i.
"""


def make_multipliers(n):
    # TODO
    pass
