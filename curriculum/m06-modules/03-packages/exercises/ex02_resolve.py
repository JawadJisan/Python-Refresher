"""Exercise 2 · Load something by its dotted name

Tools like uvicorn ("main:app") and Django settings find your code from a
string. Write `resolve(path)` that takes "package.module:attribute" and returns
the attribute, using importlib.import_module and getattr.

    resolve("math:sqrt")             -> the math.sqrt function
    resolve("json.decoder:JSONDecodeError") -> that exception class
    resolve("os.path:join")          -> os.path.join

A path without ":" raises ValueError.
"""

import importlib


def resolve(path):
    # TODO
    pass
