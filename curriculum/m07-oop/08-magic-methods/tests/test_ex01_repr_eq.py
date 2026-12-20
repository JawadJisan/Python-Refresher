from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_repr_eq")


def test_repr():
    assert repr(ex.Point(1, 2)) == "Point(1, 2)"
    assert str([ex.Point(0, 0)]) == "[Point(0, 0)]"


def test_eq():
    assert ex.Point(1, 2) == ex.Point(1, 2)
    assert ex.Point(1, 2) != ex.Point(2, 1)


def test_other_types():
    assert (ex.Point(1, 2) == (1, 2)) is False
    assert ex.Point(1, 2) != None  # noqa: E711


def test_hashable():
    assert len({ex.Point(1, 2), ex.Point(1, 2), ex.Point(3, 4)}) == 2
