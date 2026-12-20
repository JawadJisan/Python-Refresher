from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_sep_and_end")


def test_print_date(capsys):
    ex.print_date(20, 12, 2026)
    assert capsys.readouterr().out == "20/12/2026\n"


def test_print_loading_is_one_line(capsys):
    ex.print_loading()
    assert capsys.readouterr().out == "Loading...\n"
