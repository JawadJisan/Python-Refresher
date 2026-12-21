"""Exercise 2 · A thread-safe counter

Write a class `HitCounter` that many threads can use at once:

- `HitCounter()` starts with no hits, and has a `lock` attribute (a threading.Lock).
- `hit(page)` adds 1 to that page's count, holding `self.lock` while it does.
- `count(page)` returns the hits for a page (0 if never hit).
- `top(n)` returns the n most-hit pages as [(page, hits), ...], most first.

The tests hammer it from 8 threads and also check that `hit` really uses the lock.
(Hint: collections.Counter does the counting and has most_common.)
"""

import threading
from collections import Counter


class HitCounter:
    # TODO
    pass
