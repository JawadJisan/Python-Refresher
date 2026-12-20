from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_rotate")


def test_by_two():
    assert ex.rotate([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]


def test_k_bigger_than_len():
    assert ex.rotate([1, 2, 3], 4) == [3, 1, 2]


def test_zero_and_full_turn_give_a_copy():
    data = [1, 2, 3]
    assert ex.rotate(data, 0) == [1, 2, 3]
    assert ex.rotate(data, 3) == [1, 2, 3]
    assert ex.rotate(data, 0) is not data


def test_empty():
    assert ex.rotate([], 3) == []
