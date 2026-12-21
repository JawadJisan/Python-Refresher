"""Exercise 1 · Walk every page"""


def iter_items(get_page):
    cursor = None
    while True:
        page = get_page(cursor)
        yield from page.get("items", [])
        cursor = page.get("next")
        if cursor is None:
            return
