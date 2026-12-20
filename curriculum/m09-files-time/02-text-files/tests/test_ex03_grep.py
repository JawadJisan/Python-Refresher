from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_grep")


def test_grep(tmp_path):
    path = tmp_path / "log.txt"
    path.write_text("start\nERROR disk full\nok\nok\nanother error\n", encoding="utf-8")
    assert ex.grep(path, "error") == [(2, "ERROR disk full"), (5, "another error")]


def test_no_matches(tmp_path):
    path = tmp_path / "log.txt"
    path.write_text("all good\n", encoding="utf-8")
    assert ex.grep(path, "error") == []
