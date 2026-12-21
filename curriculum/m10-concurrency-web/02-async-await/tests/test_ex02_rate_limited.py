import asyncio
import time

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_rate_limited")


class Tracker:
    def __init__(self):
        self.running = 0
        self.peak = 0

    async def work(self, item):
        self.running += 1
        self.peak = max(self.peak, self.running)
        await asyncio.sleep(0.05)
        self.running -= 1
        return item * 2


def test_order_and_values():
    assert asyncio.run(ex.run_limited([3, 1, 2], Tracker().work, limit=2)) == [6, 2, 4]


def test_never_exceeds_limit():
    tracker = Tracker()
    asyncio.run(ex.run_limited(range(10), tracker.work, limit=3))
    assert tracker.peak == 3


def test_still_concurrent():
    start = time.perf_counter()
    asyncio.run(ex.run_limited(range(8), Tracker().work, limit=4))
    assert time.perf_counter() - start < 0.3  # two rounds of 0.05 s, not eight
