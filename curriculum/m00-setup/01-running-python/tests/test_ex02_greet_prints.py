from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_greet_prints")


def test_prints_greeting(capsys):
    ex.greet("Ada")
    assert capsys.readouterr().out == "Hello, Ada!\n"


def test_works_for_other_names(capsys):
    ex.greet("Linus")
    assert capsys.readouterr().out == "Hello, Linus!\n"
