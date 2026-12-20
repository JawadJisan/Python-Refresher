import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_vector")
V = ex.Vector


def test_add():
    assert V(1, 2) + V(3, 4) == V(4, 6)


def test_scale_both_sides():
    assert V(1, 2) * 3 == V(3, 6)
    assert 3 * V(1, 2) == V(3, 6)


def test_abs_and_repr():
    assert abs(V(3, 4)) == 5.0
    assert repr(V(1, 2)) == "Vector(1, 2)"


def test_unsupported():
    with pytest.raises(TypeError):
        V(1, 2) + 5
