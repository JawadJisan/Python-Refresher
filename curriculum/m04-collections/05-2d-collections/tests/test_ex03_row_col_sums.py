from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_row_col_sums")


def test_two_by_three():
    assert ex.totals([[1, 2, 3], [4, 5, 6]]) == ([6, 15], [5, 7, 9])


def test_single_row():
    assert ex.totals([[2, 2]]) == ([4], [2, 2])
