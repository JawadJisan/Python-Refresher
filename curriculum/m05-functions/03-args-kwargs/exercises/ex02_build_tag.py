"""Exercise 2 · HTML tags from keyword arguments

Write `tag(name, text, **attrs)` that returns an HTML string. Attributes
appear in the order given, as key="value". Because `class` is a Python
keyword, callers write class_; strip one trailing underscore from attribute
names.

    tag("a", "Docs", href="/docs")              -> '<a href="/docs">Docs</a>'
    tag("p", "Hi")                              -> '<p>Hi</p>'
    tag("span", "x", class_="pill", id="n1")    -> '<span class="pill" id="n1">x</span>'
"""


def tag(name, text):  # TODO: accept any keyword attributes
    pass
