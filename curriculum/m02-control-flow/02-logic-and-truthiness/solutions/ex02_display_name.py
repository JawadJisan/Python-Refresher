"""Exercise 2 · Display name with a fallback"""


def display_name(name):
    return (name or "").strip() or "Anonymous"
