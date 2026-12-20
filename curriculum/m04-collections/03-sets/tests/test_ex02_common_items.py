from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_common_items")


def test_common_sorted_unique():
    assert ex.in_common(["ada", "bo", "cy", "bo"], ["cy", "di", "bo"]) == ["bo", "cy"]


def test_nothing_in_common():
    assert ex.in_common([1, 2], [3]) == []


def test_returns_list():
    assert type(ex.in_common([1], [1])) is list
