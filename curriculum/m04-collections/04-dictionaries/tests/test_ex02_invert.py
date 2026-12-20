from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_invert")


def test_shared_values():
    assert ex.invert({"a": 1, "b": 2, "c": 1}) == {1: ["a", "c"], 2: ["b"]}


def test_unique_values():
    assert ex.invert({"x": "y"}) == {"y": ["x"]}


def test_empty():
    assert ex.invert({}) == {}
