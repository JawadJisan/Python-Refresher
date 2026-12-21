import asyncio
import time

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_fetch_all_async")


async def slow_upper(name):
    await asyncio.sleep(0.2)
    return name.upper()


def test_results():
    assert asyncio.run(ex.fetch_all(["a", "b"], slow_upper)) == {"a": "A", "b": "B"}


def test_concurrent():
    start = time.perf_counter()
    asyncio.run(ex.fetch_all(list("abcde"), slow_upper))
    assert time.perf_counter() - start < 0.6


def test_empty():
    assert asyncio.run(ex.fetch_all([], slow_upper)) == {}
