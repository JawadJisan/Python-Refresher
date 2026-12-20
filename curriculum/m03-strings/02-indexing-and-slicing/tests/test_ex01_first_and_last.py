from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_first_and_last")


def test_word():
    assert ex.first_and_last("Python") == "Pn"


def test_two_chars():
    assert ex.first_and_last("ab") == "ab"


def test_one_char():
    assert ex.first_and_last("a") == "a"


def test_empty():
    assert ex.first_and_last("") == ""
