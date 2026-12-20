import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_defaults")


def test_class_limits():
    assert (ex.Account.MIN_WITHDRAW, ex.Account.MAX_WITHDRAW) == (100, 100_000)


def test_withdraw():
    assert ex.Account("Ada", 10_000).withdraw(500) == 9_500


@pytest.mark.parametrize("amount", [25, 200_000, 20_000])
def test_rejected(amount):
    with pytest.raises(ValueError):
        ex.Account("Ada", 10_000).withdraw(amount)


def test_override_per_instance():
    vip = ex.Account("Ada", 10_000)
    vip.MIN_WITHDRAW = 10
    assert vip.withdraw(50) == 9_950
    with pytest.raises(ValueError):
        ex.Account("Bo", 10_000).withdraw(50)
