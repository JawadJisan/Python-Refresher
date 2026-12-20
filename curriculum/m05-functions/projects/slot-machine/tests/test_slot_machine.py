import random
from collections import Counter

import pytest

from pyrefresh_testing import load_exercise

sm = load_exercise(__file__, "slot_machine")


class Reels:
    """A fake rng whose choices() returns planned rows."""

    def __init__(self, *rows):
        self.rows = iter(rows)

    def choices(self, population, weights=None, k=1):
        assert k == 3
        assert weights == list(sm.SYMBOLS.values())
        return list(next(self.rows))


def feed(monkeypatch, *answers):
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))


def test_spin_is_weighted():
    rng = random.Random(0)
    counts = Counter(symbol for _ in range(3000) for symbol in sm.spin(rng))
    assert all(len(sm.spin(rng)) == 3 for _ in range(10))
    assert counts["🍒"] > counts["🍉"] > counts["🔔"] > counts["⭐"]


@pytest.mark.parametrize(
    ("row", "expected"),
    [
        (["⭐", "⭐", "⭐"], 200),
        (["🍒", "🍒", "🍒"], 30),
        (["🍒", "🍋", "🍒"], 10),
        (["🍋", "🍋", "🍒"], 0),
        (["🍉", "🔔", "⭐"], 0),
    ],
)
def test_payout(row, expected):
    assert sm.payout(row, 10) == expected


@pytest.mark.parametrize(
    ("text", "expected"), [("10", 10), (" 100 ", 100), ("0", None), ("101", None), ("ten", None)]
)
def test_parse_bet(text, expected):
    assert sm.parse_bet(text, 100) == expected


def test_play_session(monkeypatch, capsys):
    feed(monkeypatch, "10", "500", "10", "q")
    final = sm.play(100, rng=Reels("🍒🍋🍒", "🔔🔔🔔"))
    assert final == 190
    assert capsys.readouterr().out == (
        "🍒 | 🍋 | 🍒\nYou won $10!\nBalance: $100\n"
        "Bet a whole number from 1 to 100.\n"
        "🔔 | 🔔 | 🔔\nYou won $100!\nBalance: $190\n"
        "Thanks for playing! Final balance: $190\n"
    )


def test_play_until_broke(monkeypatch, capsys):
    feed(monkeypatch, "5")
    assert sm.play(5, rng=Reels("🍉🔔⭐")) == 0
    assert capsys.readouterr().out.endswith(
        "No win.\nBalance: $0\nYou're out of money.\nThanks for playing! Final balance: $0\n"
    )
