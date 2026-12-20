"""Exercise 1 · Pull a path apart

Write `describe(path_text)` that returns a dict with the "name", "stem",
"suffix" and "parent" (as a POSIX string with forward slashes) of the path.

    describe("reports/2026/sales.final.csv")
    -> {"name": "sales.final.csv", "stem": "sales.final", "suffix": ".csv",
        "parent": "reports/2026"}
"""

from pathlib import PurePosixPath


def describe(path_text):
    # TODO (PurePosixPath behaves the same on every OS)
    pass
