from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_squares_of_evens")


def test_basic():
    assert ex.squares_of_evens([1, 2, 3, 4]) == [4, 16]


def test_negatives_and_zero():
    assert ex.squares_of_evens([-2, 0, 7]) == [4, 0]


def test_empty():
    assert ex.squares_of_evens([]) == []
