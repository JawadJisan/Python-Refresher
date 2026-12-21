"""Exercise 3 · A cache with a time-to-live

Write a class `TTLCache(fetch, ttl, clock=time.monotonic)`:

- `get(key)` returns a cached value if it was fetched less than `ttl` seconds
  ago (by `clock()`), otherwise calls `fetch(key)`, stores the value with the
  current time, and returns it.
- `clear()` empties the cache.

    weather = TTLCache(fetch_weather, ttl=600)
    weather.get("Dhaka")   # calls the API
    weather.get("Dhaka")   # cached for 10 minutes

If fetch raises, don't cache anything. The next get should try again.
"""

import time


class TTLCache:
    # TODO
    pass
