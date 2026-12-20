import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_account")


def test_deposit_withdraw():
    acct = ex.Account("Ada", 100)
    assert acct.deposit(50) == 150
    assert acct.withdraw(30) == 120
    assert acct.balance == 120


@pytest.mark.parametrize(
    ("method", "amount"), [("deposit", 0), ("withdraw", -5), ("withdraw", 500)]
)
def test_invalid(method, amount):
    acct = ex.Account("Ada", 100)
    with pytest.raises(ValueError):
        getattr(acct, method)(amount)
    assert acct.balance == 100


def test_balance_is_read_only():
    acct = ex.Account("Ada", 100)
    with pytest.raises(AttributeError):
        acct.balance = 1_000_000
