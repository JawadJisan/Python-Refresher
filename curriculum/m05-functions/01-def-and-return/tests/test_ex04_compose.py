from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_compose")


def double(x):
    return x * 2


def test_with_named_function():
    assert ex.apply_twice(double, 3) == 12


def test_with_method():
    assert ex.apply_twice(str.strip, "  hi  ") == "hi"


def test_calls_exactly_twice():
    calls = []

    def record(x):
        calls.append(x)
        return x + 1

    assert ex.apply_twice(record, 0) == 2
    assert calls == [0, 1]
