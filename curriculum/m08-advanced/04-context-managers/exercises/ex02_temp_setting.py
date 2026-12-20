"""Exercise 2 · Temporarily change a value

Write a CLASS-based context manager `temporarily(obj, key, value)` that sets
obj[key] = value on enter and restores the previous state on exit:

* if the key existed, put the old value back
* if it didn't exist, delete it again

Restoring must happen even when the block raises. __enter__ returns obj.

    config = {"debug": False}
    with temporarily(config, "debug", True):
        config["debug"] -> True
    config["debug"] -> False
"""


class temporarily:  # noqa: N801  (lowercase: it's used like a function)
    def __init__(self, obj, key, value):
        self.obj = obj
        self.key = key
        self.value = value

    # TODO: __enter__ and __exit__
