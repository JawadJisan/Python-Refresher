"""Exercise 1 · Parse a requirement line

requirements.txt lines look like "requests>=2.31", "fastapi==0.115.0",
"httpx" or "pydantic ~= 2.9  # validation". Write `parse_requirement(line)`
that returns (name, spec): the package name lowercased, and the version
specifier with spaces removed ("" if none). Comments after # are ignored.
Blank or comment-only lines return None.

    parse_requirement("requests>=2.31")            -> ("requests", ">=2.31")
    parse_requirement("Django")                     -> ("django", "")
    parse_requirement("pydantic ~= 2.9  # models")  -> ("pydantic", "~=2.9")
    parse_requirement("# just a comment")           -> None

Hint: the name is the leading run of letters, digits, "-", "_" and ".";
re.match(r"[A-Za-z0-9._-]+", line) finds it.
"""

import re


def parse_requirement(line):
    # TODO
    pass
