import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_shape_area")


def test_circle():
    assert ex.shape_area({"type": "circle", "r": 2}) == 12.57


def test_rect():
    assert ex.shape_area({"type": "rect", "w": 3, "h": 4}) == 12


def test_square_with_extra_keys():
    assert ex.shape_area({"type": "square", "side": 5, "color": "red"}) == 25


@pytest.mark.parametrize("shape", [{"type": "blob"}, {"type": "circle"}, {}])
def test_unknown(shape):
    with pytest.raises(ValueError):
        ex.shape_area(shape)
