import threading
import time

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_fetch_all")


def test_results_by_url():
    assert ex.fetch_all(["a", "b", "c"], str.upper) == {"a": "A", "b": "B", "c": "C"}


def test_runs_concurrently():
    threads = set()

    def slow(url):
        threads.add(threading.get_ident())
        time.sleep(0.2)
        return len(url)

    urls = [f"https://example.com/{n}" for n in range(8)]
    start = time.perf_counter()
    result = ex.fetch_all(urls, slow)
    assert time.perf_counter() - start < 0.8
    assert len(threads) > 1
    assert result[urls[0]] == len(urls[0])


def test_errors_propagate():
    def boom(url):
        raise ConnectionError(url)

    with pytest.raises(ConnectionError):
        ex.fetch_all(["x"], boom)


def test_empty():
    assert ex.fetch_all([], str.upper) == {}
