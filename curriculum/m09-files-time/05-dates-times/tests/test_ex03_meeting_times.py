import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_meeting_times")


@pytest.mark.parametrize(
    ("text", "src", "dst", "expected"),
    [
        ("2026-12-21 09:30", 6, -5, "2026-12-20 22:30"),
        ("2026-12-21 09:30", 6, 0, "2026-12-21 03:30"),
        ("2026-12-31 23:00", 0, 6, "2027-01-01 05:00"),
        ("2026-12-21 09:30", 5.5, 6, "2026-12-21 10:00"),
    ],
)
def test_convert(text, src, dst, expected):
    assert ex.convert_meeting(text, src, dst) == expected


def test_to_utc_iso():
    assert ex.to_utc_iso("2026-12-21 09:30", 6) == "2026-12-21T03:30:00+00:00"


def test_bad_format():
    with pytest.raises(ValueError):
        ex.convert_meeting("21/12/2026 09:30", 6, 0)
