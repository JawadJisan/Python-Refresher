from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex04_register")


def test_routing():
    router = ex.Router()

    @router.get("/")
    def home():
        return "Welcome"

    @router.get("/about")
    def about():
        return "About us"

    assert router.handle("/") == "Welcome"
    assert router.handle("/about") == "About us"
    assert router.handle("/nope") == "404 Not Found"


def test_function_unchanged():
    router = ex.Router()

    def home():
        return "hi"

    assert router.get("/")(home) is home
    assert router.routes == {"/": home}
