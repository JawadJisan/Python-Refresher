"""Exercise 2 · Load something by its dotted name"""

import importlib


def resolve(path):
    module_name, sep, attribute = path.partition(":")
    if not sep or not attribute:
        raise ValueError(f"expected 'module:attribute', got {path!r}")
    module = importlib.import_module(module_name)
    return getattr(module, attribute)
