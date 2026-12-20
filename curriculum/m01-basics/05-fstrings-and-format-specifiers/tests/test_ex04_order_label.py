from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_order_label")


def test_plural():
    assert ex.order_label(42, "ada", 3) == "#00042 | ADA        | 3 items"


def test_singular():
    assert ex.order_label(7, "grace", 1) == "#00007 | GRACE      | 1 item"
