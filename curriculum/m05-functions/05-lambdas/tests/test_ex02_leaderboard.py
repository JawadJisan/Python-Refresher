from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_leaderboard")


def test_ties_alphabetical():
    assert ex.leaderboard([("cy", 85), ("bo", 90), ("ada", 90)]) == ["ada", "bo", "cy"]


def test_empty():
    assert ex.leaderboard([]) == []
