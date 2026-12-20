from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_sign")


def test_positive():
    assert ex.sign(5) == "positive"


def test_negative_float():
    assert ex.sign(-2.5) == "negative"


def test_zero():
    assert ex.sign(0) == "zero"
