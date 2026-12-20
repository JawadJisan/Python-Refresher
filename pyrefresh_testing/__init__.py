"""Tiny helper that lets one test file check either your code or the reference solution.

Every exercise test starts with:

    from pyrefresh_testing import load_exercise
    ex = load_exercise(__file__, "ex01_greeting")

Layout it understands (relative to the test file's folder ``tests/``):

    lesson/                      project/
      exercises/ex01_x.py          starter/madlibs.py
      solutions/ex01_x.py          solution/madlibs.py
      tests/test_ex01_x.py         tests/test_madlibs.py

``uv run pytest`` loads your code (exercises/ or starter/).
``uv run pytest --solutions`` loads the reference answer (solutions/ or solution/).

The browser playground ships its own copy of this module that returns the code
typed into the editor, so the same tests run unchanged in both places.
"""

from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path
from types import ModuleType

__all__ = ["load_exercise", "using_solutions"]

_STARTER_DIRS = ("exercises", "starter")
_SOLUTION_DIRS = ("solutions", "solution")


def using_solutions() -> bool:
    return os.environ.get("PYREFRESH_SOLUTIONS") == "1"


def _find(base: Path, name: str) -> Path:
    dirs = _SOLUTION_DIRS if using_solutions() else _STARTER_DIRS
    for d in dirs:
        module_file = base / d / f"{name}.py"
        package_init = base / d / name / "__init__.py"
        if module_file.exists():
            return module_file
        if package_init.exists():
            return package_init
    raise FileNotFoundError(f"Could not find {name!r} in {[str(base / d) for d in dirs]}")


def load_exercise(test_file: str, name: str) -> ModuleType:
    """Import ``name`` from the folder next to this test's ``tests/`` folder."""
    base = Path(test_file).resolve().parent.parent
    path = _find(base, name)
    folder = path.parent if path.name != "__init__.py" else path.parent.parent

    # A unique module name per file avoids clashes between lessons that reuse names.
    unique = f"_pyrefresh_{abs(hash(str(path)))}_{name}"
    is_package = path.name == "__init__.py"
    spec = importlib.util.spec_from_file_location(
        unique,
        path,
        submodule_search_locations=[str(path.parent)] if is_package else None,
    )
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)

    # Let multi-file projects import their sibling modules (e.g. `from bank import Account`).
    sys.path.insert(0, str(folder))
    try:
        sys.modules[unique] = module
        spec.loader.exec_module(module)
    finally:
        sys.path.remove(str(folder))
    return module
