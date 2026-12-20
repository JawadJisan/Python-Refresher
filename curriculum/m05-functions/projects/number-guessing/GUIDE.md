# Number guessing: step by step

Test as you go: `uv run pytest curriculum/m05-functions/projects/number-guessing`

### Step 1 · `parse_guess`
`text.strip()`, then `isdigit()` (or `try: int(...) except ValueError`). Return `None` for anything outside the range.

### Step 2 · `hint`
Three branches, three return values. No printing here!

### Step 3 · `play`
```python
guesses = 0
while True:
    guess = parse_guess(input(f"Guess ({low}-{high}): "), low, high)
    if guess is None:
        ...            # print the message, `continue`
    guesses += 1
    ...
```
Use `is None`, not `if not guess`. Why? (Hint: what if the range includes 0?)

### Step 4 · Pluralise
`"guess" if guesses == 1 else "guesses"`. You did exactly this in M2.

### Step 5 · `main(rng=random)`
Taking `rng` as a parameter lets the tests pass a fake or seeded generator instead of patching the `random` module.
