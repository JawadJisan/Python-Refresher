"""Exercise 2 · Leaderboard with a tuple key"""


def leaderboard(scores):
    ranked = sorted(scores, key=lambda pair: (-pair[1], pair[0]))
    return [name for name, _ in ranked]
