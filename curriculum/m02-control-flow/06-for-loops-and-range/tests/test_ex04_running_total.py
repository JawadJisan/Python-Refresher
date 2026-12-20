from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_running_total")


def test_running_total():
    assert ex.running_total([1, 2, 3, 4]) == [1, 3, 6, 10]


def test_negatives():
    assert ex.running_total([5, -5, 2]) == [5, 0, 2]


def test_empty():
    assert ex.running_total([]) == []


def test_does_not_modify_input():
    data = [1, 2]
    ex.running_total(data)
    assert data == [1, 2]
