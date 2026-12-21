"""Exercise 1 · A safe GET"""


def get_json(session, url, params=None):
    r = session.get(url, params=params, timeout=10)
    r.raise_for_status()
    return r.json()
