from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_dedupe")


def test_keeps_first_occurrence_order():
    assert ex.dedupe(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]


def test_numbers():
    assert ex.dedupe([3, 1, 3, 3, 2, 1]) == [3, 1, 2]


def test_empty():
    assert ex.dedupe([]) == []
