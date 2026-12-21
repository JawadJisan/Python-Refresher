"""Exercise 2 · Shape a messy response"""

from dataclasses import dataclass


@dataclass
class Repo:
    name: str
    stars: int
    owner: str
    language: str
    license: str | None


def parse_repos(raw):
    repos = [
        Repo(
            name=item["name"],
            stars=item.get("stargazers_count", 0),
            owner=item["owner"]["login"],
            language=item.get("language") or "unknown",
            license=(item.get("license") or {}).get("spdx_id"),
        )
        for item in raw
        if item.get("name") and not item.get("archived")
    ]
    return sorted(repos, key=lambda r: (-r.stars, r.name))
