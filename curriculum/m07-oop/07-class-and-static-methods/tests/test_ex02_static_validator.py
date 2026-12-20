import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_static_validator")


@pytest.mark.parametrize("name", ["ada", "ada_99", "A" * 16])
def test_valid(name):
    assert ex.User.is_valid_username(name) is True
    assert ex.User(name).username == name


@pytest.mark.parametrize("name", ["ab", "9lives", "has space", "A" * 17, "ünï"])
def test_invalid(name):
    assert ex.User.is_valid_username(name) is False
    with pytest.raises(ValueError):
        ex.User(name)
