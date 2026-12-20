---
title: Quiz game
summary: A multiple-choice quiz driven by a list of dicts. Validated answers, feedback, and a percentage score at the end.
runtime: browser
skills: [lists of dicts, enumerate, zip, input validation, f-strings]
---

## Goal

Run a multiple-choice quiz in the terminal. The questions are **data** (a list of dicts), so adding a question never means touching the game logic.

## Requirements

1. `QUESTIONS` is a list of dicts like `{"q": "...", "options": ["...", "...", "...", "..."], "answer": "B"}`. Include at least 4 questions about Python.
2. `format_question(number, question)` returns the question text and its options as one string:

   ```text
   1. Which keyword defines a function?
   A. func
   B. def
   C. function
   D. lambda
   ```

   That's the question number, then the options labelled `A.`–`D.` (use `zip("ABCD", options)`).
3. `check_answer(question, guess)` returns `True` when the guess matches `question["answer"]`, ignoring case and spaces.
4. `ask_letter()` keeps asking `"Your answer: "` until it gets A, B, C or D (in any case), printing `Please answer A, B, C or D.` after each bad answer. It returns the uppercase letter.
5. `run_quiz(questions)` prints each question, asks for an answer, and prints `Correct!` or `Wrong! The answer was <letter>.` It returns the score.
6. `score_report(score, total)` returns `You scored <score>/<total> (<percent>%)`, with the percent rounded to a whole number. For 0 questions it returns `No questions.`
7. `main()` runs the quiz on `QUESTIONS` and prints the report.

## Example session

```text
1. Which keyword defines a function?
A. func
B. def
C. function
D. lambda
Your answer: e
Please answer A, B, C or D.
Your answer: b
Correct!
...
You scored 3/4 (75%)
```

## Stretch goals

- Shuffle the questions (and the options!) with `random.shuffle`.
- Load the questions from a JSON file (M9).
- Track which questions were missed and print them again at the end.
