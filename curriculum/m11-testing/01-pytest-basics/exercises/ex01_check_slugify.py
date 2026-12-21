"""Exercise 1 · Checks that catch bugs

`slugify(text)` turns a title into a URL slug:

    slugify("Hello World")         -> "hello-world"
    slugify("  Python 3.14!  ")    -> "python-3-14"
    slugify("Fast -- and  Fun")    -> "fast-and-fun"

Rules: lower case, letters and digits kept, every run of anything else
becomes ONE hyphen, and no hyphen at the start or end.

Write `check_slugify(slugify)`. It receives some implementation and must
`assert` enough cases that:
  - the correct implementation passes (nothing raises), and
  - each of several broken versions fails (an AssertionError).

The broken versions forget the lower-casing, keep hyphens at the edges,
don't collapse runs of separators, or drop digits. Pick cases that would
expose each mistake.
"""


def check_slugify(slugify):
    # TODO: assert slugify(...) == ... for well-chosen cases
    pass
