from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_circle")


def test_circle_area():
    assert ex.circle_area(1) == 3.14
    assert ex.circle_area(2.5) == 19.63


def test_distance():
    assert ex.distance(0, 0, 3, 4) == 5.0
    assert ex.distance(1, 1, 2, 2) == 1.41
