from pyrefresh_testing import load_exercise

qg = load_exercise(__file__, "quiz_game")

Q = {
    "q": "Which keyword defines a function?",
    "options": ["func", "def", "function", "lambda"],
    "answer": "B",
}


def feed(monkeypatch, *answers):
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))


def test_questions_are_well_formed():
    assert len(qg.QUESTIONS) >= 4
    for question in qg.QUESTIONS:
        assert question["q"]
        assert len(question["options"]) == 4
        assert question["answer"] in ("A", "B", "C", "D")


def test_format_question():
    assert qg.format_question(1, Q) == (
        "1. Which keyword defines a function?\nA. func\nB. def\nC. function\nD. lambda"
    )


def test_check_answer():
    assert qg.check_answer(Q, " b ") is True
    assert qg.check_answer(Q, "A") is False


def test_ask_letter_validates(monkeypatch, capsys):
    feed(monkeypatch, "e", "", "ab", "c")
    assert qg.ask_letter() == "C"
    assert capsys.readouterr().out == "Please answer A, B, C or D.\n" * 3


def test_run_quiz(monkeypatch, capsys):
    feed(monkeypatch, "b", "a")
    score = qg.run_quiz([Q, Q])
    out = capsys.readouterr().out
    assert score == 1
    assert "Correct!\n" in out
    assert "Wrong! The answer was B.\n" in out
    assert out.startswith("1. Which keyword")
    assert "2. Which keyword" in out


def test_score_report():
    assert qg.score_report(3, 4) == "You scored 3/4 (75%)"
    assert qg.score_report(2, 3) == "You scored 2/3 (67%)"
    assert qg.score_report(0, 0) == "No questions."
