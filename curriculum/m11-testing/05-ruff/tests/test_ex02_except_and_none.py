import ast
from pathlib import Path

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_except_and_none")
TREE = ast.parse(Path(ex.__file__).read_text(encoding="utf-8"))


def test_to_int():
    assert ex.to_int("42") == 42
    assert ex.to_int("4x", 0) == 0
    assert ex.to_int(None, -1) == -1


def test_check():
    assert ex.check(None, {"a"}) == "missing"
    assert ex.check("b", {"a"}) == "not allowed"
    assert ex.check("a", {"a"}) == "ok"


class PressesCtrlC:
    """int() of this behaves as if the user pressed Ctrl+C during the conversion."""

    def __int__(self):
        raise KeyboardInterrupt


def test_ctrl_c_is_not_swallowed():
    with pytest.raises(KeyboardInterrupt):
        ex.to_int(PressesCtrlC())


def test_no_bare_except():
    bare = [n.lineno for n in ast.walk(TREE) if isinstance(n, ast.ExceptHandler) and n.type is None]
    assert not bare, f"E722 bare except on line(s) {bare}"


def test_no_eq_none():
    lines = [
        n.lineno
        for n in ast.walk(TREE)
        if isinstance(n, ast.Compare)
        and any(isinstance(op, (ast.Eq, ast.NotEq)) for op in n.ops)
        and any(isinstance(c, ast.Constant) and c.value is None for c in n.comparators)
    ]
    assert not lines, f"E711 use `is None` on line(s) {lines}"


def test_no_not_x_in_y():
    lines = [
        n.lineno
        for n in ast.walk(TREE)
        if isinstance(n, ast.UnaryOp)
        and isinstance(n.op, ast.Not)
        and isinstance(n.operand, ast.Compare)
        and any(isinstance(op, ast.In) for op in n.operand.ops)
    ]
    assert not lines, f"E713 use `x not in y` on line(s) {lines}"
