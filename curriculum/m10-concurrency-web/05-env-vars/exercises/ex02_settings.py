"""Exercise 2 · Fail fast on bad config

Write `load_settings(env)` that builds a `Settings` from a mapping of strings
(in real code, os.environ):

- LLM_API_KEY: required.
- DATABASE_URL: required.
- MODEL: default "claude-sonnet-5-5".
- PORT: an int, default 8000.
- DEBUG: True for "1", "true", "yes", "on" (any case), otherwise False (default False).

Problems raise ValueError with ONE message listing everything wrong, e.g.

    "Missing: DATABASE_URL, LLM_API_KEY"         (names sorted, blank counts as missing)
    "PORT must be a number, got 'eighty'"

If both kinds happen, report the missing ones (they come first).
"""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    llm_api_key: str = field(repr=False)
    database_url: str = field(repr=False)
    model: str = "claude-sonnet-5-5"
    port: int = 8000
    debug: bool = False


def load_settings(env):
    # TODO
    pass
