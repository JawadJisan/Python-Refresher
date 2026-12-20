from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_pairs_with_sum")


def test_basic():
    assert ex.pairs_with_sum([1, 2, 3, 4], 5) == [(1, 4), (2, 3)]


def test_duplicates_are_different_positions():
    assert ex.pairs_with_sum([2, 2, 2], 4) == [(2, 2), (2, 2), (2, 2)]


def test_no_self_pairing():
    assert ex.pairs_with_sum([5], 10) == []


def test_none_found():
    assert ex.pairs_with_sum([1, 2], 10) == []
