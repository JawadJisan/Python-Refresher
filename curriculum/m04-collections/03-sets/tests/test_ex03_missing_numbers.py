from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_missing_numbers")


def test_two_missing():
    assert ex.missing([3, 1, 5], 5) == [2, 4]


def test_none_missing():
    assert ex.missing([1, 2, 3], 3) == []


def test_all_missing():
    assert ex.missing([], 3) == [1, 2, 3]


def test_duplicates_ignored():
    assert ex.missing([1, 1, 3], 3) == [2]
