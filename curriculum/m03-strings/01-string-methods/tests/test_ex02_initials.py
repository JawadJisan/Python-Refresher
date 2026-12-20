from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_initials")


def test_two_names():
    assert ex.initials("ada lovelace") == "A.L."


def test_extra_spaces():
    assert ex.initials("  grace   brewster hopper") == "G.B.H."


def test_empty():
    assert ex.initials("") == ""
