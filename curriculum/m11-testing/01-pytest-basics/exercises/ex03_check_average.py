"""Exercise 3 · Floats and pytest.approx

`average(numbers)` returns the mean as a float, and raises
ValueError("no numbers") for an empty list:

    average([1, 2])          -> 1.5
    average([0.1, 0.2])      -> 0.15000000000000002   (floats!)
    average([])              -> ValueError

Write `check_average(average)`. Compare floats with pytest.approx, never
with ==. Broken versions use integer division (//), divide by len+1, or
return 0 for an empty list instead of raising.
"""

import pytest


def check_average(average):
    # TODO
    pass
