"""Exercise 3 · Timeout with a fallback

LLM calls sometimes hang. Write `async def ask_with_fallback(ask, prompt, seconds, fallback)`:

- Return `await ask(prompt)` if it finishes within `seconds`.
- If it takes longer, cancel it and return `fallback`.
- If `ask` raises any other exception, let it propagate.

(Hint: `async with asyncio.timeout(seconds):` raises TimeoutError.)
"""

import asyncio


async def ask_with_fallback(ask, prompt, seconds, fallback):
    # TODO
    pass
