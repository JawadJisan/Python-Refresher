import pytest

from pyrefresh_testing import load_exercise

sc = load_exercise(__file__, "shopping_cart")


def test_add_new_and_existing():
    cart = {}
    sc.add_item(cart, " Apple ", 0.5, 2)
    sc.add_item(cart, "apple", 0.99, 1)
    assert cart == {"apple": {"price": 0.5, "qty": 3}}


def test_add_default_qty():
    cart = {}
    sc.add_item(cart, "bread", 2.25)
    assert cart["bread"]["qty"] == 1


@pytest.mark.parametrize(("price", "qty"), [(1, 0), (1, -2), (-1, 1)])
def test_add_rejects_bad_values(price, qty):
    cart = {}
    with pytest.raises(ValueError):
        sc.add_item(cart, "x", price, qty)
    assert cart == {}


def test_remove_some_and_all():
    cart = {"apple": {"price": 0.5, "qty": 3}, "bread": {"price": 2.25, "qty": 1}}
    sc.remove_item(cart, "apple", 2)
    assert cart["apple"]["qty"] == 1
    sc.remove_item(cart, "APPLE", 5)
    assert "apple" not in cart
    sc.remove_item(cart, "bread")
    assert cart == {}


def test_remove_missing_raises():
    with pytest.raises(KeyError):
        sc.remove_item({}, "ghost")


def test_total():
    cart = {"apple": {"price": 0.5, "qty": 3}, "bread": {"price": 2.25, "qty": 1}}
    assert sc.cart_total(cart) == 3.75
    assert sc.cart_total({}) == 0


def test_format_cart():
    cart = {"apple": {"price": 0.5, "qty": 3}, "bread": {"price": 2.25, "qty": 1}}
    assert sc.format_cart(cart) == "Apple x3: $1.50\nBread x1: $2.25\nTotal: $3.75"


def test_format_empty():
    assert sc.format_cart({}) == "Your cart is empty."


def test_main(monkeypatch, capsys):
    replies = iter(["apple", "0.5", "3", "Bread", "2.25", "1", "q"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))
    sc.main()
    assert capsys.readouterr().out == "Apple x3: $1.50\nBread x1: $2.25\nTotal: $3.75\n"
