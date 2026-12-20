from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_triangle")


def test_three():
    assert ex.triangle(3) == "#\n##\n###"


def test_one():
    assert ex.triangle(1) == "#"


def test_zero():
    assert ex.triangle(0) == ""
