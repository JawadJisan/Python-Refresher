from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_chunk")


def test_uneven():
    assert ex.chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]


def test_even():
    assert ex.chunk(list("abcdef"), 3) == [["a", "b", "c"], ["d", "e", "f"]]


def test_size_bigger_than_list():
    assert ex.chunk([1, 2], 5) == [[1, 2]]


def test_empty():
    assert ex.chunk([], 3) == []
