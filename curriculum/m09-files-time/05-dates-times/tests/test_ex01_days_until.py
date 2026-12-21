from datetime import date

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_days_until")


@pytest.mark.parametrize(
    ("today", "month", "day", "expected"),
    [
        (date(2026, 12, 21), 12, 25, 4),
        (date(2026, 12, 21), 12, 21, 0),
        (date(2026, 12, 21), 1, 1, 11),
        (date(2026, 12, 22), 12, 21, 364),
        (date(2027, 12, 22), 12, 21, 365),  # 2028 is a leap year
    ],
)
def test_days_until(today, month, day, expected):
    assert ex.days_until(today, month, day) == expected
