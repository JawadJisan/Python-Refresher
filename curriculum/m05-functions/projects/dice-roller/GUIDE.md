# Dice roller: step by step

Test as you go: `uv run pytest curriculum/m05-functions/projects/dice-roller`

### Step 1 · Faces as data
```python
FACES = {
    1: ["│       │", "│   ●   │", "│       │"],
    ...
}
```
Then `die_lines` is just the top border, the 3 rows from the dict, and the bottom border.

### Step 2 · Side by side
Each die is a list of 5 lines. You need line 0 of every die, then line 1 of every die, and so on. `zip(*dice)` gives you exactly those groups (remember transpose from M4?).
```python
dice = [die_lines(v) for v in values]
rows = [" ".join(parts) for parts in zip(*dice)]
```

### Step 3 · The rest
`parse_count` is the familiar validation pattern from earlier projects. `main` asks, rolls, prints `render(...)`, then prints the total.

> On Windows terminals the box characters need UTF-8 output. Use `chcp 65001`, or Windows Terminal, which works out of the box. The browser playground is fine.
