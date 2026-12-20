"""Exercise 1 · repr and equality

Give `Point(x, y)`:

    __repr__   -> "Point(1, 2)"
    __eq__     True when x and y match; return NotImplemented for non-Points
    __hash__   consistent with __eq__, so points work in sets/dict keys

    Point(1, 2) == Point(1, 2) -> True
    Point(1, 2) == (1, 2)      -> False   (no crash!)
    len({Point(1, 2), Point(1, 2)}) -> 1
"""


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # TODO
