"""Exercise 3 · Defaults with dict spreading"""

DEFAULTS = {"theme": "light", "font": 14, "lang": "en"}


def with_defaults(options):
    return {**DEFAULTS, **options}
