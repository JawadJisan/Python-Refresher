"""Exercise 3 · Ask forgiveness, not permission"""


def describe_all(items):
    results = []
    for item in items:
        try:
            results.append(item.describe())
        except AttributeError:
            results.append(f"{type(item).__name__} (no description)")
    return results
