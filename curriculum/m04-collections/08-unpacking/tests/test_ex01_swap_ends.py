from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_swap_ends")


def test_four():
    assert ex.swap_ends([1, 2, 3, 4]) == [4, 2, 3, 1]


def test_two():
    assert ex.swap_ends(["a", "b"]) == ["b", "a"]


def test_short_lists_are_copies():
    data = [7]
    result = ex.swap_ends(data)
    assert result == [7]
    assert result is not data
    assert ex.swap_ends([]) == []
