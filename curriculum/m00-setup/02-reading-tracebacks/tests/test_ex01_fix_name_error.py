from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_fix_name_error")


def test_full_name():
    assert ex.full_name("Ada", "Lovelace") == "Ada Lovelace"
