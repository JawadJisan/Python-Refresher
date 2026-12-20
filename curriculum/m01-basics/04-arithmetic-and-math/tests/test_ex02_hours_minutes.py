import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_hours_minutes")


@pytest.mark.parametrize("total, expected", [(130, (2, 10)), (45, (0, 45)), (120, (2, 0))])
def test_to_hours_minutes(total, expected):
    assert tuple(ex.to_hours_minutes(total)) == expected


def test_format_duration():
    assert ex.format_duration(130) == "2h 10m"
    assert ex.format_duration(5) == "0h 5m"
