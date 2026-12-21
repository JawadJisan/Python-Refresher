import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_assert_same_items")


def test_same_items_any_order():
    assert ex.assert_same_items(["b", "a", "a"], ["a", "b", "a"]) is None


def test_reports_both_sides():
    with pytest.raises(AssertionError) as info:
        ex.assert_same_items(["apple", "plum"], ["kiwi", "apple"])
    assert str(info.value) == "missing: ['kiwi'] | unexpected: ['plum']"


def test_only_missing():
    with pytest.raises(AssertionError, match=r"^missing: \['b', 'c'\]$"):
        ex.assert_same_items(["a"], ["c", "a", "b"])


def test_counts_duplicates():
    with pytest.raises(AssertionError, match=r"^unexpected: \['a'\]$"):
        ex.assert_same_items(["a", "a"], ["a"])
