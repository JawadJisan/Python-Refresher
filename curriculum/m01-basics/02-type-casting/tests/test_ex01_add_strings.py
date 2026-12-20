from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_add_strings")


def test_adds_not_concatenates():
    assert ex.add_strings("2", "3") == 5


def test_whitespace_and_negatives():
    assert ex.add_strings(" 10", "-4 ") == 6


def test_returns_int():
    assert type(ex.add_strings("1", "1")) is int
