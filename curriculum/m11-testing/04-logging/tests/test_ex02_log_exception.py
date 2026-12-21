import json
import logging

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_log_exception")


def test_valid_json_merges(caplog):
    assert ex.load_settings('{"theme": "dark"}') == {"theme": "dark", "font_size": 14}
    assert caplog.records == []


def test_bad_json_logs_error_with_traceback(caplog):
    result = ex.load_settings("{theme: dark")
    assert result == {"theme": "light", "font_size": 14}
    [record] = caplog.records
    assert record.levelno == logging.ERROR
    assert record.getMessage() == "bad settings, using defaults (12 chars)"
    assert record.exc_info is not None, "use logger.exception(...) so the traceback is kept"
    assert record.exc_info[0] is json.JSONDecodeError


def test_defaults_are_not_shared(caplog):
    ex.load_settings("nope")["theme"] = "changed"
    assert ex.DEFAULTS["theme"] == "light"
