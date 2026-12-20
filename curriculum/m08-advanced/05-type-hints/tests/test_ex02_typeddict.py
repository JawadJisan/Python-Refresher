from typing import Literal, get_args, get_type_hints, is_typeddict

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_typeddict")


def test_status_literal():
    assert set(get_args(ex.Status)) == {"pending", "paid", "shipped"}


def test_order_shape():
    assert is_typeddict(ex.Order)
    assert get_type_hints(ex.Order) == {
        "id": int,
        "status": Literal["pending", "paid", "shipped"],
        "items": list[str],
    }


def test_summarize():
    orders = [
        {"id": 1, "status": "paid", "items": ["pen"]},
        {"id": 2, "status": "pending", "items": []},
        {"id": 3, "status": "paid", "items": []},
    ]
    assert ex.summarize(orders) == {"paid": 2, "pending": 1}
    assert get_type_hints(ex.summarize)["return"] == dict[str, int]
