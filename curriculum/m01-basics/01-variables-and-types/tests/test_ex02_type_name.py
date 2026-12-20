import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_type_name")


@pytest.mark.parametrize(
    "value, expected",
    [(42, "int"), (4.2, "float"), ("42", "str"), (True, "bool"), (None, "NoneType")],
)
def test_type_name(value, expected):
    assert ex.type_name(value) == expected
