import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_parse_command")


def test_go():
    assert ex.parse_command("go north") == "Going north"


def test_take_several():
    assert ex.parse_command("take lamp key") == "Taking lamp, key"


def test_take_one():
    assert ex.parse_command("take sword") == "Taking sword"


def test_look():
    assert ex.parse_command("look") == "You look around"


@pytest.mark.parametrize("word", ["quit", "exit"])
def test_quit(word):
    assert ex.parse_command(word) == "Bye"


@pytest.mark.parametrize("text", ["go", "take", "dance", "", "go north now"])
def test_unknown(text):
    assert ex.parse_command(text) == "Unknown command"
