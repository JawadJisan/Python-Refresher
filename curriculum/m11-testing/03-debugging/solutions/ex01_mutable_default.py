"""Exercise 1 · The tag that won't go away

The default list is created once, when `def` runs, and shared by every
call. Use None as the default and make a new list inside.
"""


def add_tag(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags
