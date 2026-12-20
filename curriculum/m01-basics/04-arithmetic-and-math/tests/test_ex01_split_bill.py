from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_split_bill")


def test_default_tip():
    assert ex.split_bill(100, 4) == 27.5


def test_no_tip():
    assert ex.split_bill(90, 3, 0) == 30.0


def test_rounds_to_cents():
    assert ex.split_bill(50, 3, 15) == 19.17
