"""Exercise 3 · Module names <-> file paths"""


def module_to_path(name, package=False):
    base = name.replace(".", "/")
    return f"{base}/__init__.py" if package else f"{base}.py"


def path_to_module(path):
    path = path.removesuffix(".py").removesuffix("/__init__")
    return path.replace("/", ".")
