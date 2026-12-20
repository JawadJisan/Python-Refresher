"""Exercise 4 · Ranking

`scores` is a dict of name -> points. Write `ranking(scores)` that returns the
names ordered by points (highest first); players with equal points are
ordered alphabetically.

    ranking({"cy": 85, "ada": 90, "bo": 90}) -> ["ada", "bo", "cy"]

Hint: sorted is stable. Sort the names alphabetically first, then sort that
result by score with key=scores.get and reverse=True.
"""


def ranking(scores):
    # TODO
    pass
