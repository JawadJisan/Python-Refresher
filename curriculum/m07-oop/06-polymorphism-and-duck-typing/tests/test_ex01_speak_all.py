from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex01_speak_all")


def test_chorus():
    assert ex.chorus([ex.Cat("Tom"), ex.Dog("Rex"), ex.Cow("Bess")]) == [
        "Tom says Meow",
        "Rex says Woof",
        "Bess says Moo",
    ]


def test_duck_typed():
    class Duck:
        def speak(self):
            return "Quack"

    assert ex.chorus([Duck()]) == ["Quack"]
