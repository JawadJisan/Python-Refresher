from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_find_index")


def test_found():
    assert ex.find_index(["a", "b", "c"], "b") == 1


def test_first_match():
    assert ex.find_index([1, 2, 1], 1) == 0


def test_missing():
    assert ex.find_index(["a", "b"], "z") == -1


def test_empty():
    assert ex.find_index([], "a") == -1
