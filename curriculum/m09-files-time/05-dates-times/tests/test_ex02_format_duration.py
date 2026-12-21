from datetime import timedelta

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_format_duration")


@pytest.mark.parametrize(
    ("delta", "expected"),
    [
        (timedelta(0), "0s"),
        (timedelta(seconds=9), "9s"),
        (timedelta(minutes=5, seconds=9), "5m 09s"),
        (timedelta(hours=1, minutes=5), "1h 05m 00s"),
        (timedelta(days=2, hours=3, seconds=1), "2d 3h 00m 01s"),
        (timedelta(seconds=59.9), "59s"),
        (timedelta(days=1, seconds=5), "1d 0h 00m 05s"),
    ],
)
def test_format(delta, expected):
    assert ex.format_duration(delta) == expected


def test_negative():
    with pytest.raises(ValueError):
        ex.format_duration(timedelta(seconds=-1))
