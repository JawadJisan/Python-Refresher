from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_censor")


def test_case_insensitive():
    assert ex.censor("I love Java and java", ["java"]) == "I love **** and ****"


def test_whole_words_only():
    assert ex.censor("javascript is not java", ["java"]) == "javascript is not ****"


def test_nothing_banned():
    assert ex.censor("no change here", ["x"]) == "no change here"


def test_several_words():
    assert ex.censor("bad very BAD worse", ["bad", "worse"]) == "*** very *** *****"
