from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_without")


def test_removes_all():
    assert ex.without([1, 2, 1, 3, 1], 1) == [2, 3]


def test_missing_value():
    assert ex.without(["a"], "z") == ["a"]


def test_original_untouched():
    data = [1, 2, 1]
    result = ex.without(data, 1)
    assert data == [1, 2, 1]
    assert result is not data
