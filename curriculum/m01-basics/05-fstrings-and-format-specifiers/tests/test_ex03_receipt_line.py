from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_receipt_line")


def test_short_item():
    assert ex.receipt_line("Coffee", 3.5) == "Coffee..........    3.50"


def test_longer_price():
    assert ex.receipt_line("Croissant", 12.25) == "Croissant.......   12.25"


def test_always_24_chars():
    assert len(ex.receipt_line("Tea", 1)) == 24
