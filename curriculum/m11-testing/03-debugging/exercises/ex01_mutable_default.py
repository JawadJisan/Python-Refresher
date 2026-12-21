"""Exercise 1 · The tag that won't go away

    add_tag("urgent")           -> ["urgent"]
    add_tag("later")            -> ["later"]      but it returns ["urgent", "later"]!
    add_tag("x", ["a"])         -> ["a", "x"]

Find out why (try print(id(tags)) on each call), then fix it so every
call without `tags` starts from a new empty list. When a list IS passed
in, add to that list and return it.
"""


def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags
