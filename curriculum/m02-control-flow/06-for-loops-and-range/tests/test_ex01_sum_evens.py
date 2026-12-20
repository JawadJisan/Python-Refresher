from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_sum_evens")


def test_inclusive_end():
    assert ex.sum_evens(10) == 30


def test_odd_end():
    assert ex.sum_evens(7) == 12


def test_zero():
    assert ex.sum_evens(0) == 0
