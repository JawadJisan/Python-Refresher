from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_average")


def test_many():
    assert ex.average(1, 2, 3, 4) == 2.5


def test_one():
    assert ex.average(10) == 10.0


def test_none():
    assert ex.average() is None


def test_spread_a_list():
    assert ex.average(*[2, 4]) == 3.0
