---
title: async / await
summary: "Coroutines, `asyncio.run`, `gather` (Promise.all), `TaskGroup`, timeouts and limiting concurrency with a `Semaphore`. The model behind FastAPI and async LLM clients."
runtime: browser
requires: [advanced/iterators-and-generators, concurrency-web/threading]
---

## The idea

You know this from JS, and the keywords are the same. The big difference is that **Python has no event loop running by default**. You start one, once, at the top of your program:

```python
import asyncio

async def fetch(name):                  # calling fetch("a") makes a coroutine; nothing runs yet
    await asyncio.sleep(1)              # never time.sleep here: it blocks the whole loop
    return name.upper()

async def main():
    a = await fetch("a")                              # one at a time
    b, c = await asyncio.gather(fetch("b"), fetch("c"))   # concurrently, like Promise.all
    print(a, b, c)

asyncio.run(main())                     # start the loop, run main, close the loop
```

- **`asyncio.run(main())`** is the entry point. Call it once, from sync code. (Notebooks and the playground's top level already have a loop, so there you can write `await` directly.)
- **`gather(*coros)`** returns results in argument order. With `return_exceptions=True` it works like `Promise.allSettled`.
- **`asyncio.create_task(coro)`** starts work in the background, like calling an async function in JS without `await`. Keep a reference and `await` it later.
- **`async with asyncio.TaskGroup() as tg:`** (3.11+) starts tasks with `tg.create_task(...)` and waits for all of them. If one fails, it cancels the rest, so nothing is left running in the background.
- **`async with asyncio.timeout(5):`** cancels whatever is inside after 5 seconds (`TimeoutError`).
- **`asyncio.Semaphore(5)`** limits how many things run at once, which you need to respect an API's rate limit.

**Sync and async don't mix freely.** An `async def` can call normal functions, but a normal function can't `await`. A slow *blocking* call (`requests.get`, `time.sleep`) inside async code freezes everything. Use an async library (`httpx.AsyncClient`, the async OpenAI/Anthropic clients) or push the blocking call to a thread with `await asyncio.to_thread(fn, *args)`.

## JS → Python

| JS | Python |
|---|---|
| `async function f() {}` | `async def f():` |
| `await p` | `await coro` |
| `Promise.all([a(), b()])` | `await asyncio.gather(a(), b())` |
| `Promise.allSettled` | `gather(..., return_exceptions=True)` |
| `Promise.race` | `asyncio.wait(tasks, return_when=FIRST_COMPLETED)` |
| `setTimeout(r, 1000)` as a promise | `await asyncio.sleep(1)` |
| `AbortSignal.timeout(5000)` | `async with asyncio.timeout(5):` |
| `p-limit(5)` | `asyncio.Semaphore(5)` |
| `for await (const x of stream)` | `async for x in stream:` |
| the loop is always running | `asyncio.run(main())` starts it |

## Examples

[▶ examples/gather_demo.py](examples/gather_demo.py)

## Common mistakes

- **Forgetting `await`.** `result = fetch("a")` gives a coroutine object, plus `RuntimeWarning: coroutine 'fetch' was never awaited`.
- **`time.sleep` or `requests.get` inside `async def`** blocks the loop, so nothing else runs. Use `asyncio.sleep` or an async client.
- **`asyncio.run` inside code that's already async** raises `RuntimeError: asyncio.run() cannot be called from a running event loop`. Just `await`.
- **Awaiting in a loop when you meant to run things concurrently.** `for u in urls: await fetch(u)` is sequential. Use `gather` or a `TaskGroup`.
- **Fire-and-forget `create_task` without keeping a reference.** The task can be garbage-collected mid-flight. Store it, or use a `TaskGroup`.

## Teach it

- Live-code the JS version and the Python version side by side. The only real surprise is `asyncio.run`.
- Time a sequential loop of three 1-second sleeps against `gather` (about 3 s against 1 s).
- Add `time.sleep(1)` inside one coroutine and watch `gather` slow down. That's what a blocking call does to a FastAPI server.
