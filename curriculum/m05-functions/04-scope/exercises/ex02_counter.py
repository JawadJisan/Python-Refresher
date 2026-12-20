"""Exercise 2 · A counter closure

Write `make_counter(start=0, step=1)` that returns a function. Each call of
that function advances the count by `step` and returns the new value.
Counters made by separate calls are independent.

    c = make_counter()
    c(), c(), c()          -> 1, 2, 3
    d = make_counter(10, 5)
    d(), d()               -> 15, 20
"""


def make_counter(start=0, step=1):
    # TODO: define an inner function that uses `nonlocal`
    pass
