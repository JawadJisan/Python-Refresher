# Hangman: step by step

Test as you go: `uv run pytest curriculum/m05-functions/projects/hangman`

### Step 1 · State is just values
`guessed` is a **set** of letters and `lives` is an int. There's no global state. Each function takes what it needs.

### Step 2 · `masked`
```python
" ".join(ch if ch in guessed else "_" for ch in word)
```

### Step 3 · `check_guess` doesn't mutate
Only classify. `play` decides what to do with the result: add to `guessed`, lose a life, print. Keeping "decide" separate from "do" is what makes it testable.

Check validity with `len(text) == 1 and text in string.ascii_lowercase`. Note that `"ab".isalpha()` is True, so `isalpha` alone isn't enough.

### Step 4 · `is_solved`
`set(word) <= guessed`: is every letter of the word in the guessed set? That's set subset from M4.

### Step 5 · The loop
`while lives > 0 and not is_solved(word, guessed):`, then the end message after the loop.
