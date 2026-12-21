"""Exercise 1 · gather"""

import asyncio


async def fetch_all(names, fetch):
    results = await asyncio.gather(*(fetch(n) for n in names))
    return dict(zip(names, results, strict=True))
