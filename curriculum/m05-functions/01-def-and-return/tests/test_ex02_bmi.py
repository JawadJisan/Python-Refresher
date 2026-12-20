import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_bmi")


@pytest.mark.parametrize(
    ("w", "h", "expected"),
    [
        (70, 1.75, (22.9, "normal")),
        (50, 1.8, (15.4, "underweight")),
        (85, 1.75, (27.8, "overweight")),
        (110, 1.7, (38.1, "obese")),
    ],
)
def test_bmi(w, h, expected):
    assert ex.bmi(w, h) == expected
