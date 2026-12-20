"""Exercise 4 · Area from a dict"""

import math


def shape_area(shape):
    match shape:
        case {"type": "circle", "r": r}:
            return round(math.pi * r * r, 2)
        case {"type": "rect", "w": w, "h": h}:
            return round(w * h, 2)
        case {"type": "square", "side": side}:
            return round(side * side, 2)
        case _:
            raise ValueError("unknown shape")
