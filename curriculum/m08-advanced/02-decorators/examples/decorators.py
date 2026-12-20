import functools
import time


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.perf_counter() - start:.4f}s")
        return result

    return wrapper


def retry(times):                         # a decorator FACTORY: takes arguments...
    def decorator(func):                  # ...and returns the real decorator
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError as err:
                    print(f"attempt {attempt} failed: {err}")
            raise ConnectionError(f"gave up after {times} attempts")

        return wrapper

    return decorator


@timer
def total(n):
    """Add up 0..n-1."""
    return sum(range(n))


print(total(1_000_000), total.__name__, total.__doc__)

calls = iter([ConnectionError("timeout"), ConnectionError("reset"), "200 OK"])


@retry(times=3)
def fetch():
    outcome = next(calls)
    if isinstance(outcome, Exception):
        raise outcome
    return outcome


print(fetch())


@functools.cache                          # memoisation from the standard library
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(80))
