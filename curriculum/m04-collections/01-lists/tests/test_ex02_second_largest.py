from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_second_largest")


def test_duplicates_of_max():
    assert ex.second_largest([4, 9, 2, 9, 7]) == 7


def test_negatives():
    assert ex.second_largest([-1, -5, -3]) == -3


def test_not_enough_distinct():
    assert ex.second_largest([5, 5]) is None
    assert ex.second_largest([]) is None


def test_input_unchanged():
    data = [3, 1, 2]
    ex.second_largest(data)
    assert data == [3, 1, 2]
