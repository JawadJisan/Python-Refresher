"""Exercise 4 · Ranking"""


def ranking(scores):
    alphabetical = sorted(scores)
    return sorted(alphabetical, key=scores.get, reverse=True)
