from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_call_counter")


def test_positional():
    assert ex.call_with_log(pow, 2, 10) == (1024, "pow(2 args, 0 kwargs)")


def test_keyword_passed_through():
    assert ex.call_with_log(sorted, [3, 1], reverse=True) == ([3, 1], "sorted(1 args, 1 kwargs)")


def test_own_function():
    def greet(name, *, loud=False):
        return name.upper() if loud else name

    assert ex.call_with_log(greet, "ada", loud=True) == ("ADA", "greet(1 args, 1 kwargs)")
