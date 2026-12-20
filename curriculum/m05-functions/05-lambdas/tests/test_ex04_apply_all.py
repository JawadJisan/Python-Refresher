from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_apply_all")


def test_slugify_pipeline():
    result = ex.pipeline("  Hello World ", str.strip, str.lower, lambda s: s.replace(" ", "-"))
    assert result == "hello-world"


def test_order_matters():
    assert ex.pipeline(3, lambda n: n + 1, lambda n: n * 10) == 40


def test_no_steps():
    assert ex.pipeline(5) == 5
