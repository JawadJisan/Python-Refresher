import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_parse_int")


def test_valid():
    assert ex.parse_int(" 42 ") == 42


def test_invalid_uses_default():
    assert ex.parse_int("4.2", 0) == 0
    assert ex.parse_int("abc") is None


def test_other_errors_still_raise():
    with pytest.raises(TypeError):
        ex.parse_int(None)
