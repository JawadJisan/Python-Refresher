# Quiz game: step by step

Test as you go: `uv run pytest curriculum/m04-collections/projects/quiz-game`

### Step 1 · Data first
Write `QUESTIONS` as a list of dicts. Keep the options a list of 4 strings and the answer a single uppercase letter.

### Step 2 · `format_question`
```python
lines = [f"{number}. {question['q']}"]
for letter, option in zip("ABCD", question["options"]):
    lines.append(f"{letter}. {option}")
return "\n".join(lines)
```

### Step 3 · `check_answer` and `ask_letter`
Normalise with `.strip().upper()`. For `ask_letter`, use the `while True` + validation pattern from M2, checking `in ("A", "B", "C", "D")`, or `in "ABCD"` with a non-empty check, because `"" in "ABCD"` is True!

### Step 4 · `run_quiz`
`for number, question in enumerate(questions, start=1):` print, ask, check, count.

### Step 5 · `score_report`
`round(score / total * 100)`. Guard `total == 0` first, or you'll hit ZeroDivisionError.
