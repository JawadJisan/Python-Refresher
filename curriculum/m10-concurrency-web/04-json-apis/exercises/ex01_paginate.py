"""Exercise 1 · Walk every page

An API returns items one page at a time. `get_page(cursor)` returns a dict like

    {"items": [...], "next": "abc123"}   # or "next": None (or missing) on the last page

The first call uses cursor=None. Write a generator `iter_items(get_page)` that
yields every item from every page, fetching the next page only when it's needed.

    list(iter_items(get_page)) -> all items in order

(The tests check that taking only the first item fetches only one page.)
"""


def iter_items(get_page):
    # TODO: loop, yield from the items, follow "next" until it's None
    pass
