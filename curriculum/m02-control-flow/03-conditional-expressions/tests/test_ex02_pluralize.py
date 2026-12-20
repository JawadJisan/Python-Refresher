from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_pluralize")


def test_singular():
    assert ex.pluralize(1, "apple") == "1 apple"


def test_plural():
    assert ex.pluralize(3, "apple") == "3 apples"


def test_zero_is_plural():
    assert ex.pluralize(0, "apple") == "0 apples"
