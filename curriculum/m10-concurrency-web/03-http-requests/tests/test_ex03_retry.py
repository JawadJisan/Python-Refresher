import json

import pytest
import requests

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_retry")


# A fake requests.Session: no network, real Response objects.
def response(status=200, body=None, url="https://api.test/"):
    r = requests.Response()
    r.status_code = status
    r._content = json.dumps(body if body is not None else {}).encode()
    r.headers["Content-Type"] = "application/json"
    r.url = url
    r.reason = "OK" if status < 400 else "Error"
    return r


class FakeSession:
    """Returns (or raises) the queued replies in order and records every call."""

    def __init__(self, *replies):
        self.replies = list(replies)
        self.calls = []

    def _next(self, method, url, **kwargs):
        self.calls.append({"method": method, "url": url, **kwargs})
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        reply.url = url
        return reply

    def get(self, url, **kwargs):
        return self._next("GET", url, **kwargs)

    def post(self, url, **kwargs):
        return self._next("POST", url, **kwargs)


def run(session, retries=3):
    waits = []
    result = ex.get_with_retry(session, "https://api.test/", retries=retries, sleep=waits.append)
    return result, waits


def test_first_try_works():
    assert run(FakeSession(response(200, {"ok": 1}))) == ({"ok": 1}, [])


def test_retries_5xx_and_connection_errors_with_backoff():
    session = FakeSession(
        response(503), requests.ConnectionError("reset"), response(429), response(200, {"ok": 2})
    )
    assert run(session) == ({"ok": 2}, [1, 2, 4])
    assert all(call.get("timeout") for call in session.calls)


def test_gives_up_after_retries():
    session = FakeSession(*[response(500) for _ in range(3)])
    waits = []
    with pytest.raises(requests.HTTPError):
        ex.get_with_retry(session, "https://api.test/", retries=2, sleep=waits.append)
    assert waits == [1, 2]
    assert len(session.calls) == 3


def test_last_connection_error_is_raised():
    session = FakeSession(requests.Timeout("slow"), requests.Timeout("still slow"))
    with pytest.raises(requests.Timeout):
        ex.get_with_retry(session, "https://api.test/", retries=1, sleep=lambda s: None)


@pytest.mark.parametrize("status", [400, 401, 404])
def test_client_errors_are_not_retried(status):
    session = FakeSession(response(status), response(200, {}))
    with pytest.raises(requests.HTTPError):
        run(session)
    assert len(session.calls) == 1
