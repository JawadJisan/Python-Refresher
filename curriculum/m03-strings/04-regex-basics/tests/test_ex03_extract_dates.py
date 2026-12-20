from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_extract_dates")


def test_two_dates():
    text = "Release 2026-12-01, hotfix 2027-01-15."
    assert ex.extract_dates(text) == [(2026, 12, 1), (2027, 1, 15)]


def test_ints_not_strings():
    (date,) = ex.extract_dates("on 2026-03-09")
    assert all(type(part) is int for part in date)


def test_none():
    assert ex.extract_dates("nothing here") == []
