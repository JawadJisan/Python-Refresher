"""Exercise 3 · Module-level state runs once"""

_REGISTRY = {}


def register(name, func):
    if name in _REGISTRY:
        raise ValueError(f"{name} already registered")
    _REGISTRY[name] = func


def run(name, *args):
    return _REGISTRY[name](*args)


def names():
    return sorted(_REGISTRY)
