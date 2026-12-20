from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_uppercase")


def test_uppercases():
    @ex.uppercase
    def greet(name, punctuation="!"):
        return f"hello {name}{punctuation}"

    assert greet("ada") == "HELLO ADA!"
    assert greet("bo", punctuation="?") == "HELLO BO?"


def test_keeps_metadata():
    @ex.uppercase
    def greet():
        """Say hi."""
        return "hi"

    assert greet.__name__ == "greet"
    assert greet.__doc__ == "Say hi."
