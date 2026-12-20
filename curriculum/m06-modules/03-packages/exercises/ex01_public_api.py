"""Exercise 1 · Public names of a module

Write `public_names(module)` that returns the sorted list of a module's
public names:

* if the module defines __all__, return sorted(__all__)
* otherwise every name in vars(module) that does NOT start with "_"

    import json;  public_names(json)  -> its __all__, sorted
    (a module with no __all__ and names greet, _helper) -> ["greet"]
"""


def public_names(module):
    # TODO
    pass
