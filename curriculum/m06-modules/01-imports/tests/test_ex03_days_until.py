from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_days_until")


def test_future():
    assert ex.days_until("2026-12-25", "2026-12-20") == 5


def test_past():
    assert ex.days_until("2026-01-01", "2026-12-20") == -353


def test_leap_year():
    assert ex.days_until("2028-03-01", "2028-02-28") == 2
