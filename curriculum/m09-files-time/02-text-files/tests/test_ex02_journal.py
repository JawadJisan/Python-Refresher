from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_journal")


def test_append_and_read(tmp_path):
    path = tmp_path / "journal.txt"
    ex.add_entry(path, "learned pathlib")
    ex.add_entry(path, "wrote tests. lots of them")
    assert path.read_text(encoding="utf-8") == "1. learned pathlib\n2. wrote tests. lots of them\n"
    assert ex.read_entries(path) == ["learned pathlib", "wrote tests. lots of them"]


def test_missing_file(tmp_path):
    assert ex.read_entries(tmp_path / "none.txt") == []
