from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_mixin")


def test_to_json():
    assert ex.Product("pen", 1.5).to_json() == '{"name": "pen", "price": 1.5}'


def test_to_dict_is_a_copy_without_private():
    p = ex.Product("pen", 1.5)
    d = p.to_dict()
    d["name"] = "changed"
    assert p.name == "pen"
    assert "_cache" not in d


def test_mixin_is_reusable():
    class Point(ex.JsonMixin):
        def __init__(self):
            self.x, self.y = 1, 2

    assert Point().to_json() == '{"x": 1, "y": 2}'
    assert issubclass(ex.Product, ex.JsonMixin)
