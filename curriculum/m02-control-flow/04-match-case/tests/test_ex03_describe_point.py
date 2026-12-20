from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_describe_point")


def test_origin():
    assert ex.describe_point((0, 0)) == "origin"


def test_y_axis():
    assert ex.describe_point((0, 5)) == "y-axis at 5"


def test_x_axis():
    assert ex.describe_point((3, 0)) == "x-axis at 3"


def test_general():
    assert ex.describe_point((3, -5)) == "point at 3, -5"
