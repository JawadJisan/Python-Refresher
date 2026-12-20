from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_double")


def test_returns_value():
    assert ex.double(5) == 10


def test_float():
    assert ex.double(-1.5) == -3.0


def test_prints_nothing(capsys):
    ex.double(3)
    assert capsys.readouterr().out == ""
