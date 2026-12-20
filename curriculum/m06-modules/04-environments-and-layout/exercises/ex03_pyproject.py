"""Exercise 3 · Read pyproject.toml

Python 3.11+ ships `tomllib` for reading TOML. Write `project_info(text)` that
parses a pyproject.toml string and returns a dict:

    {"name": ..., "python": <requires-python or "">,
     "dependencies": [<package names only, lowercased, sorted>]}

A dependency like "fastapi>=0.115" becomes "fastapi". Missing sections give
empty values. (Reuse the regex idea from exercise 1.)
"""

import re
import tomllib


def project_info(text):
    # TODO
    pass
