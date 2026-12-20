"""Exercise 3 · How many boxes?"""

import math


def boxes_needed(items, per_box):
    return math.ceil(items / per_box)
    # Integer-only alternative: return -(-items // per_box)
