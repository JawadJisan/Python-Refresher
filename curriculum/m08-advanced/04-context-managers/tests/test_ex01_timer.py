import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_timer")


def test_records():
    results = {}
    with ex.record_time(results, "work"):
        sum(range(1000))
    assert results["work"] >= 0


def test_records_even_on_error():
    results = {}
    with pytest.raises(ValueError), ex.record_time(results, "boom"):
        raise ValueError("x")
    assert "boom" in results
