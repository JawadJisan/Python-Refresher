from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_clean_lines")


def test_mixed():
    lines = ["# config", "", "host = x ", "   # note", "port = 1"]
    assert ex.clean_lines(lines) == ["host = x", "port = 1"]


def test_hash_inside_line_is_kept():
    assert ex.clean_lines(["color = #fff"]) == ["color = #fff"]


def test_all_skipped():
    assert ex.clean_lines(["", "  ", "#"]) == []
