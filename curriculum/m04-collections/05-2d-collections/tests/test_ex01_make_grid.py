from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_make_grid")


def test_shape_and_fill():
    assert ex.make_grid(2, 3, 0) == [[0, 0, 0], [0, 0, 0]]


def test_rows_are_independent():
    grid = ex.make_grid(3, 3, ".")
    grid[0][0] = "X"
    assert grid[1][0] == "."
    assert grid[2][0] == "."


def test_empty():
    assert ex.make_grid(0, 5, 0) == []
