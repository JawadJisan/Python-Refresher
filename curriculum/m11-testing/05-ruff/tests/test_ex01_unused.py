import ast
from pathlib import Path

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_unused")
TREE = ast.parse(Path(ex.__file__).read_text(encoding="utf-8"))


def loaded_names(tree):
    return {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}


def test_behaviour_unchanged():
    assert ex.initials("ada  lovelace") == "A.L."
    assert ex.initials("grace brewster hopper") == "G.B.H."
    assert ex.initials("") == ""


def test_no_unused_imports():
    imported = set()
    for node in ast.walk(TREE):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            imported |= {(alias.asname or alias.name).split(".")[0] for alias in node.names}
    unused = imported - loaded_names(TREE)
    assert not unused, f"F401 unused imports: {sorted(unused)}"


def test_no_unused_variables():
    for func in (n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef)):
        stored = {
            n.id for n in ast.walk(func) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)
        }
        unused = stored - loaded_names(func)
        assert not unused, f"F841 unused variables in {func.name}(): {sorted(unused)}"
