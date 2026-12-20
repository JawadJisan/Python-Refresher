from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_closest")


def test_tie_takes_first():
    assert ex.closest([4, 7, 11, 20], 9) == 7
    assert ex.closest([4, 11, 7, 20], 9) == 11


def test_exact():
    assert ex.closest([1, 5, 9], 5) == 5


def test_empty():
    assert ex.closest([], 5) is None
