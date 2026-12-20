"""Exercise 1 · Parse a requirement line"""

import re


def parse_requirement(line):
    line = line.split("#", 1)[0].strip()
    if not line:
        return None
    match = re.match(r"[A-Za-z0-9._-]+", line)
    name = match.group(0)
    spec = line[match.end() :].replace(" ", "")
    return name.lower(), spec
