from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_top_words")


def test_top_two():
    assert ex.top_words("the cat and the hat and the bat", 2) == [("the", 3), ("and", 2)]


def test_case_insensitive():
    assert ex.top_words("Go go GO stop", 1) == [("go", 3)]


def test_empty():
    assert ex.top_words("", 3) == []
