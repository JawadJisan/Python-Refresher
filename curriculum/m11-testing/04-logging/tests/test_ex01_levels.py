import logging

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_levels")


@pytest.fixture
def logs(caplog):
    caplog.set_level(logging.DEBUG)
    return caplog


def summary(caplog):
    return [(r.levelname, r.getMessage()) for r in caplog.records]


def test_logger_named_after_module():
    assert isinstance(ex.logger, logging.Logger)
    assert ex.logger.name == ex.__name__


def test_normal_order(logs):
    assert ex.process_order(7, 3) is True
    assert summary(logs) == [("INFO", "processing order 7")]


def test_large_order(logs):
    assert ex.process_order(8, 101) is True
    assert summary(logs) == [
        ("INFO", "processing order 8"),
        ("WARNING", "large order 8: 101 items"),
    ]


def test_exactly_100_is_not_large(logs):
    ex.process_order(9, 100)
    assert [r.levelname for r in logs.records] == ["INFO"]


def test_invalid_quantity(logs):
    assert ex.process_order(10, 0) is False
    assert summary(logs) == [
        ("INFO", "processing order 10"),
        ("ERROR", "invalid quantity 0 for order 10"),
    ]


def test_uses_arguments_not_fstrings(logs):
    ex.process_order(11, 500)
    assert [r.msg for r in logs.records] == ["processing order %s", "large order %s: %d items"]
