from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_build_tag")


def test_one_attribute():
    assert ex.tag("a", "Docs", href="/docs") == '<a href="/docs">Docs</a>'


def test_no_attributes():
    assert ex.tag("p", "Hi") == "<p>Hi</p>"


def test_class_underscore_and_order():
    assert ex.tag("span", "x", class_="pill", id="n1") == '<span class="pill" id="n1">x</span>'


def test_spread_a_dict():
    attrs = {"src": "a.png", "alt": "A"}
    assert ex.tag("img", "", **attrs) == '<img src="a.png" alt="A"></img>'
