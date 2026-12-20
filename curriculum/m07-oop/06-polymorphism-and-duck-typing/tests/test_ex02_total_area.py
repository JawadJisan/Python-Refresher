from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_total_area")


def test_known_shapes():
    assert ex.total_area([ex.Square(2), ex.Circle(1)]) == 7.14


def test_each_shape_has_area():
    assert ex.Square(3).area() == 9


def test_new_shape_needs_no_changes():
    class Triangle:
        def area(self):
            return 0.5

    assert ex.total_area([ex.Square(1), Triangle()]) == 1.5
