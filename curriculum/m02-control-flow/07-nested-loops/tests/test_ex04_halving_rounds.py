from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_halving_rounds")


def test_two_rounds():
    assert ex.halving_rounds([8, 12, 40]) == 2


def test_odd_from_the_start():
    assert ex.halving_rounds([3, 4]) == 0


def test_power_of_two():
    assert ex.halving_rounds([16]) == 4


def test_input_unchanged():
    data = [8, 12]
    ex.halving_rounds(data)
    assert data == [8, 12]
