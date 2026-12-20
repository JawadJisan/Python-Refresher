import pytest

from pyrefresh_testing import load_exercise

ng = load_exercise(__file__, "number_guessing")


def feed(monkeypatch, *answers):
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))


@pytest.mark.parametrize(("text", "expected"), [("50", 50), (" 7 ", 7), ("1", 1), ("100", 100)])
def test_parse_valid(text, expected):
    assert ng.parse_guess(text, 1, 100) == expected


@pytest.mark.parametrize("text", ["", "fifty", "4.5", "0", "101", "-3"])
def test_parse_invalid(text):
    assert ng.parse_guess(text, 1, 100) is None


def test_parse_zero_in_range():
    assert ng.parse_guess("0", 0, 10) == 0


def test_hint():
    assert ng.hint(10, 37) == "Too low!"
    assert ng.hint(50, 37) == "Too high!"
    assert ng.hint(37, 37) == "Correct!"


def test_play_session(monkeypatch, capsys):
    feed(monkeypatch, "fifty", "50", "25", "37")
    assert ng.play(37) == 3
    assert capsys.readouterr().out == (
        "Please enter a whole number from 1 to 100.\n"
        "Too high!\nToo low!\nCorrect!\nYou got it in 3 guesses!\n"
    )


def test_play_first_try_singular(monkeypatch, capsys):
    feed(monkeypatch, "5")
    assert ng.play(5, 1, 10) == 1
    assert capsys.readouterr().out.endswith("You got it in 1 guess!\n")


def test_main_uses_rng(monkeypatch, capsys):
    class FakeRng:
        def randint(self, a, b):
            assert (a, b) == (1, 100)
            return 42

    feed(monkeypatch, "42")
    ng.main(rng=FakeRng())
    assert "You got it in 1 guess!" in capsys.readouterr().out
