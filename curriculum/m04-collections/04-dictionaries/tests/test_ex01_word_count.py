from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_word_count")


def test_counts_case_insensitive():
    assert ex.word_count("The cat and the hat") == {"the": 2, "cat": 1, "and": 1, "hat": 1}


def test_order_of_first_appearance():
    assert list(ex.word_count("b a b")) == ["b", "a"]


def test_empty():
    assert ex.word_count("") == {}
