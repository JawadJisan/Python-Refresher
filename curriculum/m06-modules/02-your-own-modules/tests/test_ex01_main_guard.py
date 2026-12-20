from pyrefresh_testing import load_exercise


def test_import_prints_nothing(capsys):
    load_exercise(__file__, "ex01_main_guard")
    assert capsys.readouterr().out == ""


def test_main_prints(capsys):
    ex = load_exercise(__file__, "ex01_main_guard")
    capsys.readouterr()
    ex.main()
    assert capsys.readouterr().out == "Hello, world!\n"


def test_greet_still_works():
    ex = load_exercise(__file__, "ex01_main_guard")
    assert ex.greet("Ada") == "Hello, Ada!"
