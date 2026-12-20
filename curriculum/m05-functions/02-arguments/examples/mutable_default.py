def add_item_buggy(item, items=[]):  # noqa: B006  (ruff catches this bug!) ONE list, made once
    items.append(item)
    return items


print(add_item_buggy("a"))
print(add_item_buggy("b"))                 # ['a', 'b'] -- surprise!


def add_item(item, items=None):
    if items is None:
        items = []                         # a fresh list on every call
    items.append(item)
    return items


print(add_item("a"), add_item("b"))
