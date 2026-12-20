import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_format_duration")


@pytest.mark.parametrize(
    ("seconds", "text"),
    [
        (3723, "1h 02m 03s"),
        (123, "2m 03s"),
        (45, "45s"),
        (0, "0s"),
        (3600, "1h 00m 00s"),
        (60, "1m 00s"),
    ],
)
def test_format_duration(seconds, text):
    assert ex.format_duration(seconds) == text
