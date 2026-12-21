from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex05_remove_while_looping")


def test_neighbours_are_removed_too():
    words = ["a", "b", "tree", "c", "d"]
    ex.drop_short(words, 2)
    assert words == ["tree"]


def test_changes_the_same_list():
    words = ["hi", "x", "hello"]
    alias = words
    ex.drop_short(words, 2)
    assert alias == ["hi", "hello"]


def test_returns_none():
    assert ex.drop_short(["a"], 2) is None
