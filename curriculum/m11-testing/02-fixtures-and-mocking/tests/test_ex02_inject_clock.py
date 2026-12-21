from datetime import datetime

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_inject_clock")


def at(hour, day=1):
    """A fake clock: 2026-06-<day> at <hour>:00 (June 1st 2026 is a Monday)."""
    return lambda: datetime(2026, 6, day, hour)


@pytest.mark.parametrize(
    ("hour", "expected"),
    [
        (0, "Good morning"),
        (11, "Good morning"),
        (12, "Good afternoon"),
        (17, "Good afternoon"),
        (18, "Good evening"),
        (23, "Good evening"),
    ],
)
def test_greeting(hour, expected):
    assert ex.greeting(clock=at(hour)) == expected


def test_default_still_works():
    assert ex.greeting() in {"Good morning", "Good afternoon", "Good evening"}


@pytest.mark.parametrize(("day", "expected"), [(1, False), (5, False), (6, True), (7, True)])
def test_is_weekend(day, expected):
    assert ex.is_weekend(clock=at(9, day)) is expected
