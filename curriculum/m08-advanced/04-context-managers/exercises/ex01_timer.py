"""Exercise 1 · A @contextmanager

Write `record_time(results, label)` with contextlib.contextmanager. It
measures how long the with-block takes (time.perf_counter) and stores the
seconds in results[label], EVEN IF the block raises (the exception must
still propagate).

    results = {}
    with record_time(results, "load"):
        ...
    results["load"] -> 0.0012...
"""

import time
from contextlib import contextmanager


def record_time(results, label):
    # TODO: decorate with @contextmanager and yield
    pass
