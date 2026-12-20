import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_fix_global")


def test_returns_new_balance():
    assert ex.buy(5000, 1000) == 4000


def test_exact_amount():
    assert ex.buy(100, 100) == 0


def test_insufficient():
    with pytest.raises(ValueError, match="insufficient funds"):
        ex.buy(50, 100)
