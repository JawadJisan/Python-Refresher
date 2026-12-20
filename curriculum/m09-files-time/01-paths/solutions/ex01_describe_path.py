"""Exercise 1 · Pull a path apart"""

from pathlib import PurePosixPath


def describe(path_text):
    path = PurePosixPath(path_text)
    return {"name": path.name, "stem": path.stem, "suffix": path.suffix, "parent": str(path.parent)}
