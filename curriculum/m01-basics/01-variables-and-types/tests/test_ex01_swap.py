from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_swap")


def test_swap_numbers():
    assert ex.swap(1, 2) == (2, 1)


def test_swap_strings():
    assert ex.swap("x", "y") == ("y", "x")


def test_swap_mixed():
    assert ex.swap(None, True) == (True, None)
