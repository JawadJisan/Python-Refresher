from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_paginate")

PAGES = {
    None: {"items": [1, 2], "next": "p2"},
    "p2": {"items": [3], "next": "p3"},
    "p3": {"items": [4, 5]},
}


class Api:
    def __init__(self, pages):
        self.pages = pages
        self.calls = []

    def get_page(self, cursor):
        self.calls.append(cursor)
        return self.pages[cursor]


def test_all_items_in_order():
    api = Api(PAGES)
    assert list(ex.iter_items(api.get_page)) == [1, 2, 3, 4, 5]
    assert api.calls == [None, "p2", "p3"]


def test_lazy():
    api = Api(PAGES)
    first = next(ex.iter_items(api.get_page))
    assert first == 1
    assert api.calls == [None]


def test_explicit_none_and_empty_pages():
    api = Api({None: {"items": [], "next": "x"}, "x": {"items": ["a"], "next": None}})
    assert list(ex.iter_items(api.get_page)) == ["a"]
