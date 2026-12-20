import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_years_to_double")


@pytest.mark.parametrize(("rate", "years"), [(7, 11), (10, 8), (100, 1), (1, 70)])
def test_years(rate, years):
    assert ex.years_to_double(rate) == years


@pytest.mark.parametrize("rate", [0, -5])
def test_no_growth_raises(rate):
    with pytest.raises(ValueError):
        ex.years_to_double(rate)
