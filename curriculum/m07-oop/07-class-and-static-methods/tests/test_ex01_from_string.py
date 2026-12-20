import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_from_string")


def test_parse():
    assert ex.Money.from_string("12.50 usd") == ex.Money(12.5, "USD")


@pytest.mark.parametrize("text", ["12.50", "12 USD extra", "ten USD"])
def test_invalid(text):
    with pytest.raises(ValueError):
        ex.Money.from_string(text)


def test_subclass_gets_subclass():
    class Price(ex.Money):
        pass

    assert type(Price.from_string("1 EUR")) is Price
