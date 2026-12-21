"""Exercise 3 · A cache with a time-to-live"""

import time


class TTLCache:
    def __init__(self, fetch, ttl, clock=time.monotonic):
        self.fetch = fetch
        self.ttl = ttl
        self.clock = clock
        self._store = {}

    def get(self, key):
        now = self.clock()
        if key in self._store:
            value, saved_at = self._store[key]
            if now - saved_at < self.ttl:
                return value
        value = self.fetch(key)
        self._store[key] = (value, now)
        return value

    def clear(self):
        self._store.clear()
