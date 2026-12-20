# Encryption program: step by step

Test as you go: `uv run pytest curriculum/m03-strings/projects/encryption-program`

### Step 1 · Shift one letter
`ord("a")` is 97 and `chr(97)` is `"a"`. For a lowercase `ch`:
`chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))`. The `% 26` does the wrap-around, and it also handles negative and large shifts.

### Step 2 · `caesar`
Loop over the characters. Lowercase uses base `"a"`, uppercase base `"A"`, and anything else is appended as-is. Collect into a list and `"".join(...)`.

<details><summary>Hint: maketrans version</summary>

```python
import string
s = shift % 26
lower = string.ascii_lowercase
upper = string.ascii_uppercase
table = str.maketrans(lower + upper, lower[s:] + lower[:s] + upper[s:] + upper[:s])
return text.translate(table)
```
Slicing builds the shifted alphabet in one go.
</details>

### Step 3 · `make_key`
```python
letters = list(string.ascii_lowercase)
random.Random(seed).shuffle(letters)
return "".join(letters)
```
A seeded `Random` object is reproducible and doesn't disturb the global random state (more in M5).

### Step 4 · `substitute` / `unsubstitute`
`str.maketrans(from_chars, to_chars)` builds the table. To keep case, include both: `lower + upper` → `key + key.upper()`. Unsubstituting just swaps the two arguments.

### Step 5 · `main`
A `while True` loop for the e/d question (you did this in M2), then `int(input("Shift: "))`. Decrypting is `caesar(text, -shift)`.
