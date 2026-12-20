import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_frozen_money")


def test_equality_and_hash():
    assert ex.Money(5) == ex.Money(5.0)
    assert {ex.Money(5): "five"}[ex.Money(5)] == "five"


def test_frozen():
    with pytest.raises(AttributeError):
        ex.Money(5).amount = 10


@pytest.mark.parametrize(("amount", "currency"), [(-1, "USD"), (1, "usd"), (1, "EURO")])
def test_validation(amount, currency):
    with pytest.raises(ValueError):
        ex.Money(amount, currency)


def test_add():
    assert ex.Money(2.5).add(ex.Money(1)) == ex.Money(3.5)
    with pytest.raises(ValueError):
        ex.Money(1).add(ex.Money(1, "EUR"))
