import time
from contextlib import contextmanager, suppress


@contextmanager
def timer(label):
    start = time.perf_counter()
    try:
        yield                                      # the with-block runs here
    finally:
        print(f"{label}: {time.perf_counter() - start:.4f}s")


with timer("sum"):
    total = sum(range(1_000_000))


class Transaction:
    def __init__(self, db):
        self.db = db

    def __enter__(self):
        self.snapshot = dict(self.db)
        return self.db

    def __exit__(self, exc_type, exc, tb):
        if exc_type is not None:                   # something failed: roll back
            self.db.clear()
            self.db.update(self.snapshot)
            print(f"rolled back after {exc_type.__name__}")
        return False                               # don't swallow the error


accounts = {"ada": 100, "bo": 50}
try:
    with Transaction(accounts) as db:
        db["ada"] -= 70
        db["bo"] += 70
        raise RuntimeError("network died mid-transfer")
except RuntimeError:
    pass
print(accounts)                                    # unchanged

with suppress(KeyError):                           # ignore one specific error
    del accounts["nobody"]
print("still running")
