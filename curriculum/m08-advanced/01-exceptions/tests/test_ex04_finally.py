import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_finally")


def test_success():
    log = []
    assert ex.run_job(lambda: 42, log) == 42
    assert log == ["start", "end"]


def test_failure_reraised():
    log = []

    def boom():
        raise RuntimeError("disk full")

    with pytest.raises(RuntimeError, match="disk full"):
        ex.run_job(boom, log)
    assert log == ["start", "error: disk full", "end"]
