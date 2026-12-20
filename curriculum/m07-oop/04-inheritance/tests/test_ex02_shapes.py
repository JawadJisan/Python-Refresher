import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_shapes")


def test_describe():
    assert ex.Circle(1).describe() == "circle with area 3.14"
    assert ex.Rectangle(2, 3).describe() == "rectangle with area 6"


def test_inheritance():
    assert isinstance(ex.Circle(1), ex.Shape)
    assert ex.Rectangle(1, 1).name == "rectangle"


def test_base_area():
    with pytest.raises(NotImplementedError):
        ex.Shape("blob").area()
