import ast
from pathlib import Path

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_shadowing")


def test_summary():
    assert ex.summary(["b", " a", "b "]) == "a, b (2 unique of 3)"


def test_works_with_a_tuple():
    assert ex.summary(("x",)) == "x (1 unique of 1)"


def test_no_builtin_names_assigned():
    tree = ast.parse(Path(ex.__file__).read_text(encoding="utf-8"))
    assigned = {
        node.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store)
    }
    shadowed = assigned & {"list", "dict", "set", "str", "sum", "max", "min", "id", "type", "input"}
    assert not shadowed, f"rename these, they hide built-ins: {sorted(shadowed)}"
