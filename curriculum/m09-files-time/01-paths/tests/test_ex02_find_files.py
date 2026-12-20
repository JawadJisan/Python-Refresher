from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_find_files")


def make_tree(root):
    for rel in [
        "app/main.py",
        "app/README.md",
        "tools/build.PY",
        "notes.txt",
        "weird.py/inner.txt",
    ]:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x", encoding="utf-8")


def test_finds_recursively(tmp_path):
    make_tree(tmp_path)
    assert ex.find_files(tmp_path, ".py") == ["app/main.py", "tools/build.PY"]


def test_case_insensitive_suffix(tmp_path):
    make_tree(tmp_path)
    assert ex.find_files(tmp_path, ".TXT") == ["notes.txt", "weird.py/inner.txt"]


def test_empty(tmp_path):
    assert ex.find_files(tmp_path, ".csv") == []
