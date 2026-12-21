"""Exercise 2 · Respect the rate limit

An API allows at most `limit` requests at the same time. Write
`async def run_limited(items, worker, limit)` that calls `await worker(item)`
for every item, with **at most `limit` running at once**, and returns the
results in the same order as `items`.

    await run_limited([1, 2, 3], double, limit=2) -> [2, 4, 6]

(Hint: an asyncio.Semaphore(limit), used with `async with`, inside a small
wrapper coroutine that you gather.)
"""

import asyncio


async def run_limited(items, worker, limit):
    # TODO
    pass
