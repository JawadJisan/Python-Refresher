import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_money")


@pytest.mark.parametrize(
    "amount, expected",
    [(1234.5, "$1,234.50"), (3, "$3.00"), (1000000, "$1,000,000.00"), (0.5, "$0.50")],
)
def test_money(amount, expected):
    assert ex.money(amount) == expected
