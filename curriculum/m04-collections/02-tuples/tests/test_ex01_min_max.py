from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_min_max")


def test_returns_tuple():
    assert ex.min_max([4, 1, 9]) == (1, 9)
    assert type(ex.min_max([4, 1, 9])) is tuple


def test_single():
    assert ex.min_max([7]) == (7, 7)


def test_empty():
    assert ex.min_max([]) is None
