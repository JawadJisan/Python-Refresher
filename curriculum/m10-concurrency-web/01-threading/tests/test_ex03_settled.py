import time

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_settled")


def fake_fetch(url):
    time.sleep(0.1)
    if "bad" in url:
        raise ConnectionError("refused")
    if "slow" in url:
        raise TimeoutError("took too long")
    return url.upper()


def test_split_results_and_errors():
    urls = ["a", "bad", "b", "slow"]
    results, errors = ex.fetch_settled(urls, fake_fetch)
    assert results == {"a": "A", "b": "B"}
    assert errors == {"bad": "ConnectionError: refused", "slow": "TimeoutError: took too long"}


def test_concurrent():
    start = time.perf_counter()
    ex.fetch_settled([f"u{n}" for n in range(6)], fake_fetch)
    assert time.perf_counter() - start < 0.4


def test_empty():
    assert ex.fetch_settled([], fake_fetch) == ({}, {})
