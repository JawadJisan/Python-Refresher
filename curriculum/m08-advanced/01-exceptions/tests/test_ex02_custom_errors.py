import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_custom_errors")


def test_hierarchy():
    assert issubclass(ex.OutOfStock, ex.InventoryError)
    assert issubclass(ex.UnknownItem, ex.InventoryError)
    assert issubclass(ex.InventoryError, Exception)


def test_take():
    stock = {"pen": 3}
    assert ex.take(stock, "pen", 2) == 1
    assert stock == {"pen": 1}


def test_out_of_stock():
    stock = {"pen": 1}
    with pytest.raises(ex.OutOfStock, match="pen: only 1 left") as info:
        ex.take(stock, "pen", 5)
    assert (info.value.item, info.value.requested) == ("pen", 5)
    assert stock == {"pen": 1}


def test_unknown_caught_by_base():
    with pytest.raises(ex.InventoryError):
        ex.take({}, "ghost", 1)
