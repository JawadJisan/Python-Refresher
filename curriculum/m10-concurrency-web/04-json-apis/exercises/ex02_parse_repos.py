"""Exercise 2 · Shape a messy response

`raw` is a list of repositories as an API returns them (trimmed):

    {"name": "ai-notes", "stargazers_count": 12, "language": "Python",
     "archived": False, "owner": {"login": "jawad"}, "license": {"spdx_id": "MIT"}}

Write `parse_repos(raw)` that returns a list of `Repo` objects:

- `name`, `stars` (from stargazers_count), `owner` (from owner.login)
- `language`: the value, or "unknown" when it's missing or null
- `license`: license.spdx_id, or None when "license" is missing or null
- Skip archived repos, and skip entries without a "name".
- Sort by stars, most first. Break ties by name, A to Z.
"""

from dataclasses import dataclass


@dataclass
class Repo:
    name: str
    stars: int
    owner: str
    language: str
    license: str | None


def parse_repos(raw):
    # TODO
    pass
