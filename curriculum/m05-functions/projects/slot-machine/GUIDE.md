# Slot machine: step by step

Test as you go: `uv run pytest curriculum/m05-functions/projects/slot-machine`

### Step 1 · Weighted picks
`random.choices(population, weights=..., k=3)` picks **with replacement**, so the same symbol can repeat, which is exactly what reels do.

### Step 2 · `payout` with sets and counts
- `len(set(row)) == 1` means all three are the same.
- `row.count("🍒") == 2` means exactly two cherries.

### Step 3 · Keep the balance local
`balance = balance - bet + win` inside `play`. No `global`. This is the lesson-4 rule again.

### Step 4 · Loop shape
```python
while balance > 0:
    text = input("Bet (q to quit): ").strip().lower()
    if text == "q":
        break
    ...
else:
    print("You're out of money.")   # runs only when the loop ended without break
```
The `while ... else` from M2 fits perfectly here.

> If emoji look broken in a Windows terminal, run it in Windows Terminal or the browser playground.
