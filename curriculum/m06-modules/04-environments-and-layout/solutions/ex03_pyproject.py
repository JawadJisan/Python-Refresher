"""Exercise 3 · Read pyproject.toml"""

import re
import tomllib


def project_info(text):
    project = tomllib.loads(text).get("project", {})
    names = [
        re.match(r"[A-Za-z0-9._-]+", dep).group(0).lower()
        for dep in project.get("dependencies", [])
    ]
    return {
        "name": project.get("name", ""),
        "python": project.get("requires-python", ""),
        "dependencies": sorted(names),
    }
