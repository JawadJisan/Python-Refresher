from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_ask_until_valid")

MESSAGE = "Please enter a whole number from 0 to 120.\n"


def feed(monkeypatch, *answers):
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))


def test_valid_first_time(monkeypatch, capsys):
    feed(monkeypatch, "42")
    assert ex.ask_age() == 42
    assert capsys.readouterr().out == ""


def test_retries(monkeypatch, capsys):
    feed(monkeypatch, "abc", "150", "-3", " 42 ")
    assert ex.ask_age() == 42
    assert capsys.readouterr().out == MESSAGE * 3


def test_edges(monkeypatch):
    feed(monkeypatch, "0")
    assert ex.ask_age() == 0
    feed(monkeypatch, "120")
    assert ex.ask_age() == 120
