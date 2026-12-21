"""Exercise 1 · A safe GET

Write `get_json(session, url, params=None)` that:

- calls `session.get(url, params=params, timeout=10)` (always with a timeout!),
- raises `requests.HTTPError` for 4xx/5xx responses,
- returns the parsed JSON body.

`session` is a requests.Session in real code. The tests pass a fake one that
records how you called it.
"""

import requests


def get_json(session, url, params=None):
    # TODO
    pass
