"""Exercise 4 · The iterator protocol by hand

Write a class `Countdown(start)` that can be used in a for loop and counts
down to 1. Implement __iter__ as a generator method (yield inside __iter__),
so the SAME Countdown object can be looped over more than once.

    list(Countdown(3)) -> [3, 2, 1]
    c = Countdown(2); list(c), list(c) -> [2, 1], [2, 1]
"""


class Countdown:
    def __init__(self, start):
        self.start = start

    # TODO
