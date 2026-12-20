from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_countdown")


def test_three():
    assert ex.countdown(3) == [3, 2, 1]


def test_one():
    assert ex.countdown(1) == [1]


def test_zero_and_negative():
    assert ex.countdown(0) == []
    assert ex.countdown(-2) == []
