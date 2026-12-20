import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_valid_username")


@pytest.mark.parametrize("name", ["ada_99", "Bob", "a" * 16, "x_y_z"])
def test_valid(name):
    assert ex.is_valid_username(name) is True


@pytest.mark.parametrize("name", ["9lives", "ab", "a" * 17, "bad name", "ada!!!", "_ada", ""])
def test_invalid(name):
    assert ex.is_valid_username(name) is False
