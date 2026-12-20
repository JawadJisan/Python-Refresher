from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_distance")


def test_3_4_5():
    assert ex.distance((0, 0), (3, 4)) == 5.0


def test_diagonal():
    assert ex.distance((1, 1), (2, 2)) == 1.41


def test_same_point():
    assert ex.distance((5, -2), (5, -2)) == 0
