from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_digit_sum")


def test_small():
    assert ex.digit_sum(123) == 6


def test_with_zero_digit():
    assert ex.digit_sum(9045) == 18


def test_zero():
    assert ex.digit_sum(0) == 0
