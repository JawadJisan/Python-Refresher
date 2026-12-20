from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_middle")


def test_odd():
    assert ex.middle("abc") == "b"


def test_even():
    assert ex.middle("abcd") == "bc"
    assert ex.middle("Python") == "th"


def test_single_and_empty():
    assert ex.middle("x") == "x"
    assert ex.middle("") == ""
