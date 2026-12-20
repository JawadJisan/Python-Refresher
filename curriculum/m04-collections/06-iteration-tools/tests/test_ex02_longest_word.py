from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_longest_word")


def test_first_of_ties():
    assert ex.longest_word(["hi", "hello", "howdy"]) == "hello"


def test_single():
    assert ex.longest_word(["x"]) == "x"


def test_empty():
    assert ex.longest_word([]) is None
