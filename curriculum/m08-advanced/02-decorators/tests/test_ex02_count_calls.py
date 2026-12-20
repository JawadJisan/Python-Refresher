from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_count_calls")


def test_counts_and_returns():
    @ex.count_calls
    def add(a, b):
        return a + b

    assert add.calls == 0
    assert add(1, 2) == 3
    add(b=1, a=2)
    assert add.calls == 2
    assert add.__name__ == "add"


def test_independent_counters():
    @ex.count_calls
    def a():
        pass

    @ex.count_calls
    def b():
        pass

    a()
    assert (a.calls, b.calls) == (1, 0)
