from pyrefresh_testing import load_exercise

madlibs = load_exercise(__file__, "madlibs")

STORY = (
    "Today I went to a very fluffy place called Tiny Town.\n"
    "I saw a dragon that started to dance right in front of me!\n"
    "It was the most fluffy day ever."
)


def test_build_story_fills_and_cleans_words():
    assert madlibs.build_story("Fluffy", " dragon", "DANCE ", "tiny town") == STORY


def test_build_story_does_not_print(capsys):
    madlibs.build_story("a", "b", "c", "d")
    assert capsys.readouterr().out == ""


def test_main_asks_in_order_and_prints_story(monkeypatch, capsys):
    prompts = []
    answers = iter(["Fluffy", " dragon", "dance", "tiny town"])

    def fake_input(prompt=""):
        prompts.append(prompt)
        return next(answers)

    monkeypatch.setattr("builtins.input", fake_input)
    madlibs.main()
    assert prompts == ["Adjective: ", "Noun: ", "Verb: ", "Place: "]
    assert capsys.readouterr().out == "\n" + STORY + "\n"
