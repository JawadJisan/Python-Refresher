from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_organize")


def test_organize(tmp_path):
    for name in ["a.pdf", "b.PDF", "c.png", "Makefile"]:
        (tmp_path / name).write_text("x", encoding="utf-8")
    (tmp_path / "keep_me").mkdir()

    assert ex.organize(tmp_path) == {"pdf": 2, "png": 1, "other": 1}
    assert (tmp_path / "pdf" / "b.PDF").exists()
    assert (tmp_path / "other" / "Makefile").exists()
    assert not (tmp_path / "a.pdf").exists()
    assert (tmp_path / "keep_me").is_dir()


def test_runs_twice(tmp_path):
    (tmp_path / "x.txt").write_text("1", encoding="utf-8")
    ex.organize(tmp_path)
    (tmp_path / "y.txt").write_text("2", encoding="utf-8")
    assert ex.organize(tmp_path) == {"txt": 1}
    assert sorted(p.name for p in (tmp_path / "txt").iterdir()) == ["x.txt", "y.txt"]
