"""Exercise 4 · Recently viewed

Write `recently_viewed(visits, n)` that returns the last n **distinct** pages,
most recent first. Visiting a page again moves it to the front.

    recently_viewed(["/", "/a", "/b", "/a", "/c"], 3) -> ["/c", "/a", "/b"]

Hint: walk the visits newest first and skip pages you've already kept.
A deque or a plain list both work. Stop when you have n.
"""

from collections import deque


def recently_viewed(visits, n):
    # TODO
    pass
