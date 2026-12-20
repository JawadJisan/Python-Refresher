"""Exercise 2 · Fix the mutable default

`add_tag` has the classic bug: every call without `tags` shares ONE list.
Fix it so each call without `tags` starts from a fresh empty list.
(Keep the behaviour of appending to a list that IS passed in.)

    add_tag("python")  -> ["python"]
    add_tag("js")      -> ["js"]          (not ["python", "js"]!)
"""


def add_tag(tag, tags=[]):  # TODO: fix this signature (and the body)
    tags.append(tag)
    return tags
