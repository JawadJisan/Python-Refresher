from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_counter")


def test_default_start():
    c = ex.Counter()
    assert c.value == 0
    assert c.increment() == 1


def test_increment_by_and_reset():
    c = ex.Counter(5)
    c.increment()
    assert c.increment(3) == 9
    c.reset()
    assert c.value == 5
