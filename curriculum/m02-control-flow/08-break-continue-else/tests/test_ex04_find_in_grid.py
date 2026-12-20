from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_find_in_grid")

GRID = [[5, 1], [7, 3], [3, 0]]


def test_first_match_row_by_row():
    assert ex.find_in_grid(GRID, 3) == (1, 1)


def test_top_left():
    assert ex.find_in_grid(GRID, 5) == (0, 0)


def test_missing():
    assert ex.find_in_grid(GRID, 9) is None


def test_ragged_and_empty():
    assert ex.find_in_grid([[], [1, 2, 3]], 3) == (1, 2)
    assert ex.find_in_grid([], 1) is None
