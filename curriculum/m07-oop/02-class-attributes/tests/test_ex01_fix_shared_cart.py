from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_fix_shared_cart")


def test_separate_carts():
    a, b = ex.Shop("a"), ex.Shop("b")
    a.add_to_cart("pen")
    assert a.cart == ["pen"]
    assert b.cart == []


def test_new_shops_start_empty():
    ex.Shop("x").add_to_cart("book")
    assert ex.Shop("y").cart == []
