"""Exercise 1 · A @contextmanager"""

import time
from contextlib import contextmanager


@contextmanager
def record_time(results, label):
    start = time.perf_counter()
    try:
        yield
    finally:
        results[label] = time.perf_counter() - start
