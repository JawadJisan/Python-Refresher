import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_settings")

BASE = {"LLM_API_KEY": "sk-1", "DATABASE_URL": "sqlite:///app.db"}


def test_defaults():
    s = ex.load_settings(BASE)
    assert (s.model, s.port, s.debug) == ("claude-sonnet-5-5", 8000, False)
    assert s.llm_api_key == "sk-1"


def test_overrides():
    s = ex.load_settings({**BASE, "MODEL": "claude-haiku-5-5", "PORT": "9000", "DEBUG": "True"})
    assert (s.model, s.port, s.debug) == ("claude-haiku-5-5", 9000, True)


@pytest.mark.parametrize(("text", "expected"), [("on", True), ("0", False), ("false", False)])
def test_debug_parsing(text, expected):
    assert ex.load_settings({**BASE, "DEBUG": text}).debug is expected


def test_missing_lists_all_sorted():
    with pytest.raises(ValueError, match=r"^Missing: DATABASE_URL, LLM_API_KEY$"):
        ex.load_settings({"LLM_API_KEY": "  ", "PORT": "x"})


def test_bad_port():
    with pytest.raises(ValueError, match=r"PORT must be a number, got 'eighty'"):
        ex.load_settings({**BASE, "PORT": "eighty"})


def test_key_not_in_repr():
    assert "sk-1" not in repr(ex.load_settings(BASE))
