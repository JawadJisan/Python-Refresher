from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_greet")


def test_defaults():
    assert ex.greet("Ada") == "Hello, Ada!"


def test_positional_override():
    assert ex.greet("Ada", "Hi") == "Hi, Ada!"


def test_keyword_override():
    assert ex.greet("Ada", punctuation="?") == "Hello, Ada?"
    assert ex.greet(punctuation=".", name="Bo", greeting="Bye") == "Bye, Bo."
