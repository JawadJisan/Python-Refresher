import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_retry")


def flaky(failures, error=ConnectionError):
    state = {"calls": 0}

    def call():
        state["calls"] += 1
        if state["calls"] <= failures:
            raise error("nope")
        return "ok"

    return call, state


def test_succeeds_after_retries():
    call, state = flaky(2)
    assert ex.retry(3, exceptions=(ConnectionError,))(call)() == "ok"
    assert state["calls"] == 3


def test_gives_up():
    call, state = flaky(5)
    with pytest.raises(ConnectionError):
        ex.retry(3)(call)()
    assert state["calls"] == 3


def test_other_errors_not_retried():
    call, state = flaky(1, error=ValueError)
    with pytest.raises(ValueError):
        ex.retry(3, exceptions=(ConnectionError,))(call)()
    assert state["calls"] == 1


def test_keeps_name():
    @ex.retry(2)
    def fetch():
        return 1

    assert fetch.__name__ == "fetch"
    assert fetch() == 1
