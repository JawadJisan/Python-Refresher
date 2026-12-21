import json

import pytest
import requests

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_create_todo")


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


def test_creates_and_returns_id():
    session = FakeSession(response(201, {"id": 42, "title": "learn requests"}))
    assert ex.create_todo(session, "https://api.test", "t0k3n", "learn requests") == 42
    call = session.calls[0]
    assert call["method"] == "POST"
    assert call["url"] == "https://api.test/todos"
    assert call["json"] == {"title": "learn requests", "done": False}
    assert "data" not in call
    assert call["headers"]["Authorization"] == "Bearer t0k3n"
    assert call.get("timeout")


def test_error_status():
    with pytest.raises(requests.HTTPError):
        ex.create_todo(FakeSession(response(401, {})), "https://api.test", "bad", "x")


def test_blank_title_makes_no_request():
    session = FakeSession()
    with pytest.raises(ValueError):
        ex.create_todo(session, "https://api.test", "t", "   ")
    assert session.calls == []
