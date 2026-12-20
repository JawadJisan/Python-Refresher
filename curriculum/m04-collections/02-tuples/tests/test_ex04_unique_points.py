from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_unique_points")


def test_duplicates():
    assert ex.count_unique([[0, 0], [2, 3], [0, 0], [3, 2]]) == 3


def test_order_matters():
    assert ex.count_unique([[1, 2], [2, 1]]) == 2


def test_empty():
    assert ex.count_unique([]) == 0
