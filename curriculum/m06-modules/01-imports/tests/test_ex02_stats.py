import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_stats")


def test_summary():
    assert ex.summary([2, 4, 4, 4, 5, 5, 7, 9]) == {"mean": 5.0, "median": 4.5, "stdev": 2.14}


def test_too_few():
    with pytest.raises(ValueError):
        ex.summary([1])
