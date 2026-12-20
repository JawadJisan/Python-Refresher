from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_rectangle")


def test_attributes():
    r = ex.Rectangle(3, 4)
    assert (r.width, r.height) == (3, 4)


def test_area_perimeter():
    r = ex.Rectangle(3, 4)
    assert r.area() == 12
    assert r.perimeter() == 14


def test_square():
    assert ex.Rectangle(5, 5).is_square() is True
    assert ex.Rectangle(5, 6).is_square() is False


def test_scale_changes_object():
    r = ex.Rectangle(3, 4)
    r.scale(2)
    assert (r.width, r.height, r.area()) == (6, 8, 48)


def test_objects_are_independent():
    a, b = ex.Rectangle(1, 1), ex.Rectangle(2, 2)
    a.scale(10)
    assert b.width == 2
