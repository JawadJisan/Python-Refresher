import threading

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_safe_counter")


def test_basic_counts():
    c = ex.HitCounter()
    for page in ["/", "/", "/about", "/", "/blog", "/about"]:
        c.hit(page)
    assert c.count("/") == 3
    assert c.count("/missing") == 0
    assert c.top(2) == [("/", 3), ("/about", 2)]


def test_many_threads():
    c = ex.HitCounter()

    def worker():
        for _ in range(5_000):
            c.hit("/")

    threads = [threading.Thread(target=worker) for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert c.count("/") == 40_000


def test_hit_uses_the_lock():
    class SpyLock:
        """Counts how often the lock is taken, with `with` or with acquire()."""

        def __init__(self):
            self.real = threading.Lock()
            self.taken = 0

        def acquire(self, *args, **kwargs):
            self.taken += 1
            return self.real.acquire(*args, **kwargs)

        def release(self):
            self.real.release()

        def __enter__(self):
            self.acquire()
            return self

        def __exit__(self, *exc):
            self.release()

    c = ex.HitCounter()
    c.lock = SpyLock()
    c.hit("/")
    c.hit("/")
    assert c.lock.taken >= 2, "hit() should hold self.lock while it updates the count"
    assert not c.lock.real.locked(), "the lock must be released afterwards"
