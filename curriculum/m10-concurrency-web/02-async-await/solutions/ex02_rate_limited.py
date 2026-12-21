"""Exercise 2 · Respect the rate limit"""

import asyncio


async def run_limited(items, worker, limit):
    semaphore = asyncio.Semaphore(limit)

    async def guarded(item):
        async with semaphore:
            return await worker(item)

    return await asyncio.gather(*(guarded(item) for item in items))
