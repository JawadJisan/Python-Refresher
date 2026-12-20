from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_scoreboard")


def test_two_players():
    assert ex.scoreboard(["Ada", "Bo"], [90, 72]) == ["1. Ada - 90", "2. Bo - 72"]


def test_empty():
    assert ex.scoreboard([], []) == []
