"""Exercise 2 · Testing errors with pytest.raises"""

import pytest


def check_parse_age(parse_age):
    assert parse_age("42") == 42
    assert parse_age(" 7 ") == 7
    assert parse_age("0") == 0  # both ends of the range are allowed
    assert parse_age("150") == 150
    with pytest.raises(ValueError, match="not a number"):
        parse_age("abc")
    with pytest.raises(ValueError, match="between 0 and 150"):
        parse_age("-1")
    with pytest.raises(ValueError, match="between 0 and 150"):
        parse_age("151")
