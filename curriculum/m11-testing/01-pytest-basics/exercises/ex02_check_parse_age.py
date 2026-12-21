"""Exercise 2 · Testing errors with pytest.raises

`parse_age(text)` reads an age typed by a user:

    parse_age("42")    -> 42
    parse_age(" 7 ")   -> 7          (spaces are fine)
    parse_age("abc")   -> ValueError("not a number: 'abc'")
    parse_age("-1")    -> ValueError("age must be between 0 and 150")
    parse_age("151")   -> ValueError("age must be between 0 and 150")

Write `check_parse_age(parse_age)` with asserts AND `pytest.raises(...,
match=...)` blocks, so the correct version passes and versions that get
the range wrong, raise the wrong message, or don't strip spaces all fail.
"""

import pytest


def check_parse_age(parse_age):
    # TODO
    pass
