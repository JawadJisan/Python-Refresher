import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_parse_price")


@pytest.mark.parametrize("text, expected", [("$1,299.50", 1299.5), ("$5", 5.0), (" $0.99 ", 0.99)])
def test_parse_price(text, expected):
    assert ex.parse_price(text) == pytest.approx(expected)


def test_returns_float():
    assert type(ex.parse_price("$5")) is float
