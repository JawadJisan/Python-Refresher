"""Exercise 3 · Every path returns

This function forgets to return something on one path, so callers sometimes
get None. Fix it so it ALWAYS returns a string:

    describe_temp(35) -> "hot"
    describe_temp(20) -> "pleasant"
    describe_temp(5)  -> "cold"
"""


def describe_temp(celsius):
    if celsius >= 30:
        return "hot"
    elif celsius >= 15:
        return "pleasant"
    # TODO: what happens below 15?
