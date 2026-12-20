from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_book")


def test_generated_methods():
    a = ex.Book("Dune", "Herbert", 412)
    assert a == ex.Book("Dune", "Herbert", 412)
    assert repr(a) == "Book(title='Dune', author='Herbert', pages=412, tags=[])"


def test_tags_not_shared():
    a, b = ex.Book("a", "x", 1), ex.Book("b", "y", 2)
    a.tags.append("scifi")
    assert b.tags == []


def test_method():
    assert ex.Book("Dune", "Herbert", 412).is_long() is True
    assert ex.Book("Zine", "Me", 20).is_long() is False
