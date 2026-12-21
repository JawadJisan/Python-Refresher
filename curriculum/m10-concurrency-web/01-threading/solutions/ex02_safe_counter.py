"""Exercise 2 · A thread-safe counter"""

import threading
from collections import Counter


class HitCounter:
    def __init__(self):
        self.lock = threading.Lock()
        self._hits = Counter()

    def hit(self, page):
        with self.lock:
            self._hits[page] += 1

    def count(self, page):
        with self.lock:
            return self._hits[page]

    def top(self, n):
        with self.lock:
            return self._hits.most_common(n)
