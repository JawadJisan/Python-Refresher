"""Exercise 1 · Fetch everything at once

Write `fetch_all(urls, fetch, workers=8)` that calls `fetch(url)` for every URL
**concurrently** using a ThreadPoolExecutor, and returns a dict {url: result}.

    fetch_all(["a", "b"], str.upper) -> {"a": "A", "b": "B"}

The tests use a `fetch` that sleeps 0.2 s, and 8 URLs must finish in well
under the 1.6 s a plain loop would take. If any fetch raises, let the
exception propagate.
"""

from concurrent.futures import ThreadPoolExecutor


def fetch_all(urls, fetch, workers=8):
    # TODO: pool.map keeps the order, so zip it back with urls
    pass
