import asyncio
import time


async def call_llm(prompt, seconds):
    await asyncio.sleep(seconds)  # stands in for a network call
    return f"answer to {prompt!r}"


async def main():
    start = time.perf_counter()
    for p in ["a", "b", "c"]:
        await call_llm(p, 0.3)  # sequential: ~0.9 s
    print(f"one by one: {time.perf_counter() - start:.1f}s")

    start = time.perf_counter()
    answers = await asyncio.gather(*(call_llm(p, 0.3) for p in ["a", "b", "c"]))
    print(f"gather:     {time.perf_counter() - start:.1f}s", answers)

    async with asyncio.TaskGroup() as tg:  # structured concurrency
        t1 = tg.create_task(call_llm("x", 0.2))
        t2 = tg.create_task(call_llm("y", 0.1))
    print("task group:", t1.result(), "|", t2.result())

    try:
        async with asyncio.timeout(0.1):
            await call_llm("slow", 1)
    except TimeoutError:
        print("timed out after 0.1s")

    async def failing():
        raise ValueError("rate limited")

    print(await asyncio.gather(call_llm("ok", 0), failing(), return_exceptions=True))

    limit = asyncio.Semaphore(2)
    running = 0

    async def polite(n):
        nonlocal running
        async with limit:  # at most 2 at a time
            running += 1
            print(f"  start {n} (running: {running})")
            await asyncio.sleep(0.1)
            running -= 1

    await asyncio.gather(*(polite(n) for n in range(5)))


asyncio.run(main())
