from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_clean_name")


def test_strips_and_titles():
    assert ex.clean_name("  ada lovelace ") == "Ada Lovelace"


def test_fixes_shouting():
    assert ex.clean_name("GRACE hopper") == "Grace Hopper"
