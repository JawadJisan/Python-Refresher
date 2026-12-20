"""Exercise 4 · JSON in, JSON out"""

import json


def bump_version(text):
    data = json.loads(text)
    major, minor, patch = data["version"].split(".")
    data["version"] = f"{major}.{minor}.{int(patch) + 1}"
    return json.dumps(data, indent=2)
