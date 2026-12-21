import io
import json
import logging

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_json_formatter")


@pytest.fixture
def logger_and_output():
    out = io.StringIO()
    handler = logging.StreamHandler(out)
    handler.setFormatter(ex.JsonFormatter())
    logger = logging.getLogger("api")
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    yield logger, out
    logger.removeHandler(handler)
    logger.setLevel(logging.NOTSET)


def lines(out):
    return [json.loads(line) for line in out.getvalue().splitlines()]


def test_basic_fields(logger_and_output):
    logger, out = logger_and_output
    logger.info("user %s signed in", 7)
    assert out.getvalue() == '{"level": "INFO", "logger": "api", "message": "user 7 signed in"}\n'


def test_request_id_from_extra(logger_and_output):
    logger, out = logger_and_output
    logger.warning("slow query", extra={"request_id": "abc"})
    assert lines(out) == [
        {"level": "WARNING", "logger": "api", "message": "slow query", "request_id": "abc"}
    ]


def test_traceback_in_error_field(logger_and_output):
    logger, out = logger_and_output
    try:
        {}["missing"]
    except KeyError:
        logger.exception("lookup failed")
    [entry] = lines(out)
    assert list(entry) == ["level", "logger", "message", "error"]
    assert entry["level"] == "ERROR"
    assert "Traceback" in entry["error"] and "KeyError: 'missing'" in entry["error"]


def test_each_record_is_one_line(logger_and_output):
    logger, out = logger_and_output
    logger.info("a\nb")
    assert len(out.getvalue().splitlines()) == 1
