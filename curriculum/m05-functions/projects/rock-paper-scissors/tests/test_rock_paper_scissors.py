import pytest

from pyrefresh_testing import load_exercise

rps = load_exercise(__file__, "rock_paper_scissors")


class PlannedRng:
    def __init__(self, *moves):
        self.moves = iter(moves)

    def choice(self, options):
        move = next(self.moves)
        assert move in options
        return move


def feed(monkeypatch, *answers):
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))


def test_beats_table():
    assert rps.BEATS == {"rock": "scissors", "paper": "rock", "scissors": "paper"}


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("rock", "rock"),
        (" R ", "rock"),
        ("p", "paper"),
        ("Scissors", "scissors"),
        ("lizard", None),
        ("", None),
    ],
)
def test_normalize(text, expected):
    assert rps.normalize(text) == expected


@pytest.mark.parametrize(
    ("player", "computer", "expected"),
    [
        ("rock", "scissors", "player"),
        ("scissors", "paper", "player"),
        ("paper", "rock", "player"),
        ("rock", "paper", "computer"),
        ("paper", "paper", "tie"),
    ],
)
def test_judge(player, computer, expected):
    assert rps.judge(player, computer) == expected


def test_match_player_wins(monkeypatch, capsys):
    feed(monkeypatch, "r", "lizard", "p", "s")
    winner = rps.play_match(2, rng=PlannedRng("scissors", "paper", "paper"))
    out = capsys.readouterr().out
    assert winner == "player"
    assert out == (
        "Computer chose scissors. You win this round!\n"
        "Score: you 1 - 0 computer\n"
        "Try r, p or s.\n"
        "Computer chose paper. It's a tie!\n"
        "Score: you 1 - 0 computer\n"
        "Computer chose paper. You win this round!\n"
        "Score: you 2 - 0 computer\n"
        "You won the match!\n"
    )


def test_match_computer_wins(monkeypatch, capsys):
    feed(monkeypatch, "r")
    assert rps.play_match(1, rng=PlannedRng("paper")) == "computer"
    assert capsys.readouterr().out.endswith("Computer won the match!\n")
