"""Exercise 3 · Module-level state runs once

A module is executed once and then cached, so a module-level variable is a
simple way to share one value across a program (think: a registry).

Complete the plugin registry:

    register(name, func)   store func under name; registering a name twice
                           raises ValueError(f"{name} already registered")
    run(name, *args)       call the registered function with args; unknown
                           names raise KeyError
    names()                sorted list of registered names

Note: you MUTATE the module-level dict (no `global` needed).
"""

_REGISTRY = {}


def register(name, func):
    # TODO
    pass


def run(name, *args):
    # TODO
    pass


def names():
    # TODO
    pass
