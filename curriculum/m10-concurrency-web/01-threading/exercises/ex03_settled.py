"""Exercise 3 · All settled

`Promise.allSettled` in Python. Write `fetch_settled(urls, fetch, workers=8)`
that runs `fetch(url)` concurrently and never raises. It returns two dicts:

    results, errors = fetch_settled(urls, fetch)
    results -> {url: value} for the calls that worked
    errors  -> {url: "ExceptionType: message"} for the calls that raised

    e.g. errors == {"https://bad.example": "ConnectionError: refused"}

(Hint: pool.submit + as_completed, and future.result() inside try/except.
Map each future back to its URL with a dict.)
"""

from concurrent.futures import ThreadPoolExecutor, as_completed


def fetch_settled(urls, fetch, workers=8):
    # TODO
    pass
