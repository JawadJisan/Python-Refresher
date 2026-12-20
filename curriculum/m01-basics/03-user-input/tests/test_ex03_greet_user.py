from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_greet_user")


def fake_input(answers, prompts):
    """Replace input(): record each prompt, return the next prepared answer."""
    answers = iter(answers)

    def _input(prompt=""):
        prompts.append(prompt)
        return next(answers)

    return _input


def test_greets_and_adds_one(monkeypatch, capsys):
    prompts = []
    monkeypatch.setattr("builtins.input", fake_input([" ada ", "36"], prompts))
    ex.main()
    assert prompts == ["What's your name? ", "How old are you? "]
    assert capsys.readouterr().out == "Hello, Ada! Next year you'll be 37.\n"
