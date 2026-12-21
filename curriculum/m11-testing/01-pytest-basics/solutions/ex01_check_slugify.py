"""Exercise 1 · Checks that catch bugs"""


def check_slugify(slugify):
    assert slugify("Hello World") == "hello-world"  # lower-casing
    assert slugify("  Python 3.14!  ") == "python-3-14"  # digits kept, edges trimmed
    assert slugify("Fast -- and  Fun") == "fast-and-fun"  # runs collapse to one hyphen
    assert slugify("!wow!") == "wow"  # no hyphen at either end
