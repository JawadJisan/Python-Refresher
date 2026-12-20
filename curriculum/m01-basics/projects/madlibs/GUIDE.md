# Madlibs: step by step

Run the tests as you go: `uv run pytest curriculum/m01-basics/projects/madlibs`

### Step 1 · Write the story as a multi-line f-string
Open `starter/madlibs.py`. In `build_story`, return the three lines as one string. A triple-quoted f-string keeps the line breaks, or you can join three normal f-strings with `\n`.

<details><summary>Hint</summary>

```python
return (
    f"Today I went to a very {adjective} place called {place}.\n"
    f"I saw a {noun} that started to {verb} right in front of me!\n"
    f"It was the most {adjective} day ever."
)
```
Adjacent string literals inside parentheses are joined automatically.
</details>

### Step 2 · Clean the words first
Before building the story, normalise every word: `.strip().lower()`, but `place` gets `.strip().title()`. Reassigning the parameters is fine (`adjective = adjective.strip().lower()`).

### Step 3 · Write `main()`
Ask for the four words with the exact prompts from the spec, then `print()` an empty line and the story.

<details><summary>Hint</summary>

```python
adjective = input("Adjective: ")
...
print()
print(build_story(adjective, noun, verb, place))
```
</details>

### Step 4 · Run it for real
At the bottom of the file, `if __name__ == "__main__": main()` runs the game when you execute the file, but not when the tests import it (you'll learn why in M6):

```bash
uv run curriculum/m01-basics/projects/madlibs/starter/madlibs.py
```

### Step 5 · Pick a stretch goal
See SPEC.md.
