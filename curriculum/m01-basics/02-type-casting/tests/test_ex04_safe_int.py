from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_safe_int")


def test_valid_numbers():
    assert ex.safe_int("42") == 42
    assert ex.safe_int(" -7 ") == -7


def test_invalid_returns_default():
    assert ex.safe_int("4.2") == 0
    assert ex.safe_int("abc", -1) == -1
    assert ex.safe_int("", 99) == 99
    assert ex.safe_int("-", 5) == 5
