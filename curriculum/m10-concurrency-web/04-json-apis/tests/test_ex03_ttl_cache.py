import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_ttl_cache")


class Clock:
    def __init__(self):
        self.now = 1000.0

    def __call__(self):
        return self.now


class Fetcher:
    def __init__(self):
        self.calls = []

    def __call__(self, key):
        self.calls.append(key)
        return f"{key}#{len(self.calls)}"


def test_caches_within_ttl_and_refetches_after():
    clock, fetch = Clock(), Fetcher()
    cache = ex.TTLCache(fetch, ttl=60, clock=clock)
    assert cache.get("Dhaka") == "Dhaka#1"
    clock.now += 59
    assert cache.get("Dhaka") == "Dhaka#1"
    clock.now += 1
    assert cache.get("Dhaka") == "Dhaka#2"
    assert cache.get("Oslo") == "Oslo#3"
    assert fetch.calls == ["Dhaka", "Dhaka", "Oslo"]


def test_clear():
    clock, fetch = Clock(), Fetcher()
    cache = ex.TTLCache(fetch, ttl=60, clock=clock)
    cache.get("a")
    cache.clear()
    cache.get("a")
    assert fetch.calls == ["a", "a"]


def test_errors_are_not_cached():
    attempts = []

    def flaky(key):
        attempts.append(key)
        if len(attempts) == 1:
            raise ConnectionError("down")
        return "ok"

    cache = ex.TTLCache(flaky, ttl=60, clock=Clock())
    with pytest.raises(ConnectionError):
        cache.get("k")
    assert cache.get("k") == "ok"


def test_default_clock_works():
    cache = ex.TTLCache(str.upper, ttl=60)
    assert cache.get("a") == "A"
