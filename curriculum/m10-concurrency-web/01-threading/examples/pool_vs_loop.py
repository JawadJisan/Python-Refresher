import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def download(n):
    time.sleep(0.1)  # pretend this is a network call: the thread waits, the GIL is released
    return f"file{n}"


start = time.perf_counter()
one_by_one = [download(n) for n in range(10)]
print(f"loop: {time.perf_counter() - start:.2f}s")

start = time.perf_counter()
with ThreadPoolExecutor(max_workers=10) as pool:
    together = list(pool.map(download, range(10)))
print(f"pool: {time.perf_counter() - start:.2f}s, same results: {together == one_by_one}")


def crunch(n):
    return sum(i * i for i in range(n))  # CPU-bound: threads don't help


start = time.perf_counter()
with ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(crunch, [2_000_000] * 4))
print(f"CPU work in 4 threads: {time.perf_counter() - start:.2f}s (try it in a plain loop too)")


def flaky(n):
    time.sleep(0.05 * (5 - n))
    if n == 2:
        raise ValueError("server said no")
    return n


with ThreadPoolExecutor() as pool:
    futures = {pool.submit(flaky, n): n for n in range(5)}
    for future in as_completed(futures):  # in finishing order, not submit order
        try:
            print("done", futures[future], "->", future.result())
        except ValueError as err:
            print("failed", futures[future], "->", err)

count = 0
lock = threading.Lock()


def add_many():
    global count
    for _ in range(100_000):
        with lock:
            count += 1


threads = [threading.Thread(target=add_many) for _ in range(4)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("count with a lock:", count)
