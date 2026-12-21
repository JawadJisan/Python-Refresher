import ast
from pathlib import Path

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_modernize")
TREE = ast.parse(Path(ex.__file__).read_text(encoding="utf-8"))


def test_add_item_starts_fresh():
    assert ex.add_item("tea") == ["tea"]
    assert ex.add_item("jam") == ["jam"]
    basket = ["milk"]
    assert ex.add_item("tea", basket) == ["milk", "tea"]


def test_receipt():
    assert ex.receipt({"tea": 3.5, "jam": 2}) == "tea: 3.50\njam: 2.00\ntotal: 5.50"
    assert ex.receipt({"tea": 3.5}, discount=0.5) == "tea: 3.50\ntotal: 3.00"


def test_no_typing_aliases():
    old = {"List", "Dict", "Optional", "Union", "Set", "Tuple"}
    used = {n.id for n in ast.walk(TREE) if isinstance(n, ast.Name)} & old
    imported = {
        alias.name
        for n in ast.walk(TREE)
        if isinstance(n, ast.ImportFrom) and n.module == "typing"
        for alias in n.names
    } & old
    old_names = sorted(used | imported)
    assert not old_names, f"UP006/UP045 use built-in generics and |: {old_names}"


def test_no_percent_formatting():
    lines = [
        n.lineno
        for n in ast.walk(TREE)
        if isinstance(n, ast.BinOp)
        and isinstance(n.op, ast.Mod)
        and isinstance(n.left, ast.Constant)
        and isinstance(n.left.value, str)
    ]
    assert not lines, f"UP031 use an f-string on line(s) {lines}"


def test_no_mutable_defaults():
    for func in (n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef)):
        for default in func.args.defaults + func.args.kw_defaults:
            assert not isinstance(default, (ast.List, ast.Dict, ast.Set)), (
                f"B006 mutable default in {func.name}()"
            )
