from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_tidy_spaces")


def test_mixed_whitespace():
    assert ex.tidy("  too   many\n\tspaces  ") == "too many spaces"


def test_already_tidy():
    assert ex.tidy("fine") == "fine"


def test_only_spaces():
    assert ex.tidy(" \n ") == ""
