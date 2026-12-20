from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_word_stats")


def test_stats(tmp_path):
    path = tmp_path / "a.txt"
    path.write_text("hello world\nbye\n", encoding="utf-8", newline="\n")
    assert ex.file_stats(path) == {"lines": 2, "words": 3, "chars": 16}


def test_unicode(tmp_path):
    path = tmp_path / "b.txt"
    path.write_text("ভালো ❤", encoding="utf-8")
    assert ex.file_stats(path) == {"lines": 1, "words": 2, "chars": 6}


def test_empty(tmp_path):
    path = tmp_path / "c.txt"
    path.write_text("", encoding="utf-8")
    assert ex.file_stats(path) == {"lines": 0, "words": 0, "chars": 0}
