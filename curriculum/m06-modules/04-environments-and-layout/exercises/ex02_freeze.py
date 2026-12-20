"""Exercise 2 · Read `pip freeze` output

`pip freeze` (or `uv pip freeze`) prints installed packages as "name==version"
lines. Write `freeze_to_dict(text)` that returns {name_lowercase: version},
skipping blank lines and lines without "==".

    freeze_to_dict("httpx==0.28.1\nPyYAML==6.0.2\n\n-e ./mypkg\n")
    -> {"httpx": "0.28.1", "pyyaml": "6.0.2"}

Then write `outdated(installed, latest)` that returns the sorted names whose
installed version differs from the version in `latest` (both dicts; names
missing from `latest` are ignored).
"""


def freeze_to_dict(text):
    # TODO
    pass


def outdated(installed, latest):
    # TODO
    pass
