from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_transpose")


def test_rectangle():
    assert ex.transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]


def test_square_twice_is_identity():
    m = [[1, 2], [3, 4]]
    assert ex.transpose(ex.transpose(m)) == m


def test_lists_not_tuples():
    assert all(type(row) is list for row in ex.transpose([[1, 2]]))


def test_empty():
    assert ex.transpose([]) == []
