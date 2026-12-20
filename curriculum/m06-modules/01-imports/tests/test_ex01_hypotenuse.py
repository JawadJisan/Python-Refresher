from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_hypotenuse")


def test_classic():
    assert ex.hypotenuse(3, 4) == 5.0


def test_rounding():
    assert ex.hypotenuse(1, 1) == 1.41
