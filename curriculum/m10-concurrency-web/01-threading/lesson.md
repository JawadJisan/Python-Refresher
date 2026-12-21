---
title: Threads
summary: "`ThreadPoolExecutor` for doing many slow I/O calls at once, why the GIL means threads don't speed up CPU work, and `Lock` for shared state. Runs locally, because browsers can't start Python threads."
runtime: local
exercise_runtime: local
requires: [functions/def-and-return, modules/imports]
---

## The idea

Most backend and AI code spends its time **waiting**: on an HTTP response, a database, an LLM. Threads let one program wait on many of those at once. The easy, modern way is a pool:

```python
from concurrent.futures import ThreadPoolExecutor

def fetch(url):            # some slow, blocking I/O call
    ...

with ThreadPoolExecutor(max_workers=8) as pool:
    results = list(pool.map(fetch, urls))     # like Promise.all, results in input order
```

- `pool.map(fn, items)` runs `fn` on every item and returns results **in input order**. An exception in one call is re-raised when you reach that result.
- `pool.submit(fn, arg)` returns a `Future`. `as_completed(futures)` yields them **as they finish**, and `future.result()` returns the value or raises the call's exception.
- The `with` block waits for every task before it exits.

**The GIL.** In standard CPython, only one thread runs Python bytecode at a time. While a thread is *waiting* (on a network call, a file, `time.sleep`) it releases the lock, so threads are great for I/O-bound work and useless for CPU-bound work like big loops. For CPU work, use `ProcessPoolExecutor` (same API, separate processes) or a library that does its maths in C (NumPy). Python 3.13+ has an optional free-threaded build without the GIL, but you'll rarely need it.

**Shared state needs a lock.** `count += 1` is a read, an add and a write, and another thread can slip in between them:

```python
import threading

lock = threading.Lock()
with lock:              # only one thread at a time in here
    count += 1
```

Better still, avoid shared state: have each task **return** its result and let `map` collect them.

**Threads or async?** Threads work with any blocking library (`requests`, most database drivers). `async`/`await` (next lesson) handles thousands of concurrent waits cheaply, but every library in the chain must be async. In AI apps you'll see both.

## JS → Python

| JS | Python |
|---|---|
| `await Promise.all(urls.map(fetch))` | `list(pool.map(fetch, urls))` |
| `Promise.allSettled` | `submit` + catch each `future.result()` |
| handling results as they arrive | `for f in as_completed(futures):` |
| `worker_threads` for CPU work | `ProcessPoolExecutor` |
| JS is single-threaded, so no data races | real threads, so you need a `Lock` (or no shared state) |

## Examples

[▶ examples/pool_vs_loop.py](examples/pool_vs_loop.py)

## Common mistakes

- **Using threads to speed up CPU work.** Because of the GIL it gets no faster, and often slower.
- **Calling `pool.submit(fetch(url))`.** That calls `fetch` immediately in the current thread. Pass the function and its arguments separately: `pool.submit(fetch, url)`.
- **Never calling `.result()`.** Exceptions inside a submitted task stay hidden in the Future until you ask for the result.
- **Mutating a shared list or counter without a lock.** It works in testing and fails under load.
- **Creating a thread per item for 10,000 items.** Use a pool with a sensible `max_workers`.
- **Expecting it to work in the browser playground.** Pyodide can't start threads (`RuntimeError: can't start new thread`). Run this lesson with `uv run`.

## Teach it

- Run the example: 10 fake downloads take ~1 s in a loop and ~0.1 s in a pool. Then make the task CPU-bound and show the pool doesn't help.
- Ask "what does `pool.map` return if one call fails?", then demonstrate it.
- Show the lock-free counter. It may *look* correct in a quick run, which is exactly why race conditions are dangerous.
