from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_multiplication_table")


def test_three():
    assert ex.multiplication_table(3) == [[1, 2, 3], [2, 4, 6], [3, 6, 9]]


def test_corner():
    table = ex.multiplication_table(10)
    assert len(table) == 10
    assert table[9][9] == 100
    assert table[2][4] == 15


def test_zero():
    assert ex.multiplication_table(0) == []
