from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_flatten")


def test_flatten():
    assert ex.flatten([[1, 2], [3], [], [4, 5]]) == [1, 2, 3, 4, 5]


def test_strings_in_rows():
    assert ex.flatten([["a"], ["b", "c"]]) == ["a", "b", "c"]


def test_empty():
    assert ex.flatten([]) == []
