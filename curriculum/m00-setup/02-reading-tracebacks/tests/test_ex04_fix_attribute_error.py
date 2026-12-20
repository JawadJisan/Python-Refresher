from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_fix_attribute_error")


def test_shout():
    assert ex.shout(["world", "hello"]) == "HELLO WORLD"


def test_does_not_mutate_input():
    words = ["b", "a"]
    ex.shout(words)
    assert words == ["b", "a"], "sorted() returns a new list and leaves the input alone"
