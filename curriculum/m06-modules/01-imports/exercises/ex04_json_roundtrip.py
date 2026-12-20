"""Exercise 4 · JSON in, JSON out

Write `bump_version(text)` that takes a JSON string like a package.json, parses
it, increases the patch number of "version" ("1.4.2" -> "1.4.3") and returns
the new JSON string with an indent of 2.

    bump_version('{"name": "app", "version": "1.4.2"}')
    -> '{\n  "name": "app",\n  "version": "1.4.3"\n}'
"""


def bump_version(text):
    # TODO: json.loads -> change -> json.dumps(..., indent=2)
    pass
