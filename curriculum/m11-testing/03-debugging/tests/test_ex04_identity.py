from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_identity")


def test_equal_lists_match():
    assert ex.count_matches([[1, 2], [3], [1, 2]], [1, 2]) == 2


def test_big_numbers_and_built_strings():
    n = int("1000")
    word = "".join(["ab", "c"])
    assert ex.count_matches([1000, 999, 1000], n) == 2
    assert ex.count_matches(["abc", "abd"], word) == 1


def test_none_found():
    assert ex.count_matches([[1], [2]], [3]) == 0
