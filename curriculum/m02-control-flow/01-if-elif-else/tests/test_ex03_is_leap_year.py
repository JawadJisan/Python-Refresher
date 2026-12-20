import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_is_leap_year")


@pytest.mark.parametrize(
    ("year", "leap"), [(2024, True), (2023, False), (1900, False), (2000, True), (2100, False)]
)
def test_leap_years(year, leap):
    assert ex.is_leap_year(year) is leap
