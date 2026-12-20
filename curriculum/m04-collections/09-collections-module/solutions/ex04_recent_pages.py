"""Exercise 4 · Recently viewed"""

from collections import deque


def recently_viewed(visits, n):
    kept = deque()
    for page in reversed(visits):
        if page not in kept:
            kept.append(page)
            if len(kept) == n:
                break
    return list(kept)
