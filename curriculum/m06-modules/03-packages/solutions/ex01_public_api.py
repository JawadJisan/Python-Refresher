"""Exercise 1 · Public names of a module"""


def public_names(module):
    if hasattr(module, "__all__"):
        return sorted(module.__all__)
    return sorted(name for name in vars(module) if not name.startswith("_"))
