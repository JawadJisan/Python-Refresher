"""Exercise 1 · Add the __main__ guard

This module prints as soon as it's imported, which breaks every test that
imports it. Move the top-level code into `main()` and only call main() when
the file is run directly.

Importing must print NOTHING; calling main() prints "Hello, world!".
"""


def greet(name):
    return f"Hello, {name}!"


print(greet("world"))  # TODO: move into main() + add the guard
