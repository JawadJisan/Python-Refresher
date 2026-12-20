import pytest

from pyrefresh_testing import load_exercise

hm = load_exercise(__file__, "hangman")


def feed(monkeypatch, *answers):
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))


def test_words():
    assert len(hm.WORDS) >= 5
    assert all(w.isalpha() and w.islower() for w in hm.WORDS)


def test_masked():
    assert hm.masked("python", {"p", "o"}) == "p _ _ _ o _"
    assert hm.masked("aa", set()) == "_ _"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("", "invalid"),
        ("ab", "invalid"),
        ("1", "invalid"),
        ("é", "invalid"),
        ("o", "repeat"),
        ("t", "hit"),
        ("z", "miss"),
    ],
)
def test_check_guess(text, expected):
    guessed = {"o"}
    assert hm.check_guess("python", guessed, text) == expected
    assert guessed == {"o"}  # never mutated


def test_is_solved():
    assert hm.is_solved("noon", {"n", "o", "x"}) is True
    assert hm.is_solved("noon", {"n"}) is False


def test_play_win(monkeypatch, capsys):
    feed(monkeypatch, "C", "x", "a", "a", "?", "t")
    assert hm.play("cat") is True
    out = capsys.readouterr().out
    assert "No x.\n_ _ _" not in out  # c was already revealed
    assert "No x.\nc _ _\nLives: 5\n" in out
    assert "You already guessed a.\n" in out
    assert "Please type a single letter.\n" in out
    assert out.endswith("Yes!\nYou win! The word was cat.\n")


def test_play_lose(monkeypatch, capsys):
    feed(monkeypatch, "x", "y")
    assert hm.play("cat", lives=2) is False
    assert capsys.readouterr().out.endswith("No y.\nOut of lives. The word was cat.\n")


def test_main_uses_rng(monkeypatch, capsys):
    class Pick:
        def choice(self, options):
            return "ok"

    feed(monkeypatch, "o", "k")
    hm.main(rng=Pick())
    assert "The word was ok." in capsys.readouterr().out
