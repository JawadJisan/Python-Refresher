"""Exercise 3 · Retry with backoff"""

import time

import requests


def _worth_retrying(status):
    return status == 429 or status >= 500


def get_with_retry(session, url, retries=3, sleep=time.sleep):
    for attempt in range(retries + 1):
        last = attempt == retries
        try:
            r = session.get(url, timeout=10)
        except requests.ConnectionError, requests.Timeout:
            if last:
                raise
        else:
            if r.ok:
                return r.json()
            if last or not _worth_retrying(r.status_code):
                r.raise_for_status()
        sleep(2**attempt)
    raise AssertionError("unreachable")
