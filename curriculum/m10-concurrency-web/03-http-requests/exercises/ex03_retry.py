"""Exercise 3 · Retry with backoff

Write `get_with_retry(session, url, retries=3, sleep=time.sleep)` that GETs
`url` (timeout=10) and returns the parsed JSON, retrying when it's worth it:

- Retry on `requests.ConnectionError`, `requests.Timeout`, status 429 and any 5xx.
- Wait 1, 2, 4, ... seconds between attempts: call `sleep(1)`, then `sleep(2)`, ...
- Make at most `retries + 1` attempts in total. If the last one still fails,
  raise its error: the HTTPError for a bad status, or the connection error itself.
- Never retry other 4xx statuses (400, 401, 404...). Raise HTTPError right away.

`sleep` is a parameter so the tests don't actually wait.
"""

import time

import requests


def get_with_retry(session, url, retries=3, sleep=time.sleep):
    # TODO
    pass
