"""Exercise 3 · Parse yes/no text

`bool("false")` is True (non-empty string!), so we need our own parser.
Write `to_bool(text)`:

    - "true", "yes", "y", "1"   ->  True
    - "false", "no", "n", "0"   ->  False
    - ignore case and surrounding spaces ("  YES " -> True)
    - anything else: raise ValueError

To raise an error:  raise ValueError(f"Not a yes/no value: {text!r}")
"""


def to_bool(text):
    # TODO
    pass
