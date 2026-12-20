from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex05_index_of_max")


def test_first_of_ties():
    assert ex.index_of_max([3, 9, 2, 9]) == 1


def test_negatives():
    assert ex.index_of_max([-5, -1]) == 1


def test_single():
    assert ex.index_of_max([7]) == 0


def test_empty():
    assert ex.index_of_max([]) is None
