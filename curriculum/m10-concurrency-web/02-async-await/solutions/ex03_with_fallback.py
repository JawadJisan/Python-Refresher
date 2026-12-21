"""Exercise 3 · Timeout with a fallback"""

import asyncio


async def ask_with_fallback(ask, prompt, seconds, fallback):
    try:
        async with asyncio.timeout(seconds):
            return await ask(prompt)
    except TimeoutError:
        return fallback
