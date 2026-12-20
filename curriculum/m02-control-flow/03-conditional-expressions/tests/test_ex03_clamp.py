from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_clamp")


def test_inside():
    assert ex.clamp(5, 0, 10) == 5


def test_below():
    assert ex.clamp(-3, 0, 10) == 0


def test_above():
    assert ex.clamp(42, 0, 10) == 10


def test_floats():
    assert ex.clamp(1.5, 0.0, 1.0) == 1.0
