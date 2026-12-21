"""Exercise 3 · Never log a key

1. `mask(secret)` shows just enough to recognise a key:
   - 12+ characters: first 4 + "…" + last 4, e.g. "sk-ant-abc123xyz789" -> "sk-a…z789"
   - shorter: "****" (showing 8 of 10 characters would leak most of it)
   - empty: ""

2. `redact(text, secrets)` replaces every occurrence of each non-empty secret
   in `text` with its mask, so log lines are safe:

    redact("calling with key sk-ant-abc123xyz789", ["sk-ant-abc123xyz789"])
    -> "calling with key sk-a…z789"

   Replace longer secrets first, in case one secret contains another.
"""


def mask(secret):
    # TODO
    pass


def redact(text, secrets):
    # TODO
    pass
