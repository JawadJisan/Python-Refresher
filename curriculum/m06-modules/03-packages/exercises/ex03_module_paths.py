"""Exercise 3 · Module names <-> file paths

Write two helpers that convert between dotted module names and file paths
(forward slashes):

    module_to_path("store.cart")       -> "store/cart.py"
    module_to_path("store", package=True) -> "store/__init__.py"
    path_to_module("store/cart.py")    -> "store.cart"
    path_to_module("store/__init__.py") -> "store"
"""


def module_to_path(name, package=False):
    # TODO
    pass


def path_to_module(path):
    # TODO
    pass
