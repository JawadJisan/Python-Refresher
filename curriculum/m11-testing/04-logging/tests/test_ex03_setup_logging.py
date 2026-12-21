import io
import logging

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_setup_logging")


@pytest.fixture(autouse=True)
def clean_app_logger():
    yield
    app = logging.getLogger("app")
    for handler in list(app.handlers):
        app.removeHandler(handler)
    app.setLevel(logging.NOTSET)


def test_default_is_info(monkeypatch):
    monkeypatch.delenv("LOG_LEVEL", raising=False)
    out = io.StringIO()
    logger = ex.setup_logging(out)
    assert logger is logging.getLogger("app")
    logging.getLogger("app.db").debug("hidden")
    logging.getLogger("app.db").info("connected")
    assert out.getvalue() == "INFO app.db: connected\n"


def test_level_from_env_any_case(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "debug")
    out = io.StringIO()
    ex.setup_logging(out)
    logging.getLogger("app").debug("details")
    assert out.getvalue() == "DEBUG app: details\n"


def test_unknown_level(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "loud")
    with pytest.raises(ValueError, match="unknown log level: 'LOUD'"):
        ex.setup_logging(io.StringIO())


def test_calling_twice_does_not_duplicate(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "INFO")
    ex.setup_logging(io.StringIO())
    out = io.StringIO()
    ex.setup_logging(out)
    logging.getLogger("app").warning("once")
    assert out.getvalue() == "WARNING app: once\n"
    assert len(logging.getLogger("app").handlers) == 1
