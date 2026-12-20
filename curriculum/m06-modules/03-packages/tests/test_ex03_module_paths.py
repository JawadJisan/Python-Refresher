import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_module_paths")


def test_module_to_path():
    assert ex.module_to_path("store.cart") == "store/cart.py"
    assert ex.module_to_path("main") == "main.py"
    assert ex.module_to_path("store", package=True) == "store/__init__.py"


@pytest.mark.parametrize(
    ("path", "name"),
    [
        ("store/cart.py", "store.cart"),
        ("store/__init__.py", "store"),
        ("a/b/c.py", "a.b.c"),
        ("main.py", "main"),
    ],
)
def test_path_to_module(path, name):
    assert ex.path_to_module(path) == name
