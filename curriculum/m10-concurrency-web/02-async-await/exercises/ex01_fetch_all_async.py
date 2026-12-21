"""Exercise 1 · gather

`fetch` is an async function: `await fetch(name)` returns some data.
Write `async def fetch_all(names, fetch)` that fetches every name
**concurrently** and returns {name: result}.

    await fetch_all(["a", "b"], fetch) -> {"a": ..., "b": ...}

The test's fetch sleeps 0.2 s, and 5 names must take well under 1 s in total.
"""

import asyncio


async def fetch_all(names, fetch):
    # TODO: asyncio.gather(*(fetch(n) for n in names))
    pass
