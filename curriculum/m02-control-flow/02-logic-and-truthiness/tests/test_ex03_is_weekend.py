import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_is_weekend")


@pytest.mark.parametrize("day", ["sat", "Sat", " SUN ", "sun"])
def test_weekend(day):
    assert ex.is_weekend(day) is True


@pytest.mark.parametrize("day", ["mon", "fri", "saturday", ""])
def test_weekday(day):
    assert ex.is_weekend(day) is False
