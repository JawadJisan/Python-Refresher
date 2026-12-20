# Rock paper scissors: step by step

Test as you go: `uv run pytest curriculum/m05-functions/projects/rock-paper-scissors`

### Step 1 · The rules are data
`BEATS["rock"] == "scissors"` means rock beats scissors. So `judge` is:
```python
if player == computer: return "tie"
return "player" if BEATS[player] == computer else "computer"
```

### Step 2 · `normalize`
Build a small lookup: `SHORT = {"r": "rock", "p": "paper", "s": "scissors"}`. Check the full names first, then the shortcuts.

### Step 3 · One round at a time
Keep `scores = {"player": 0, "computer": 0}` and add to the winner's entry. A tie adds nothing.

### Step 4 · Loop until someone reaches `wins_needed`
`while max(scores.values()) < wins_needed:`. Can you see why that works?

### Step 5 · Inject `rng`
The tests pass a fake whose `choice` returns a planned move, so your code must call `rng.choice(...)` and not `random.choice(...)`.
