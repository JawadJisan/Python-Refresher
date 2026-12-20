# Banking: step by step

Test as you go: `uv run pytest curriculum/m06-modules/projects/banking`
Run it: `cd curriculum/m06-modules/projects/banking/starter && uv run main.py`

### Step 1 · `bank/accounts.py`
Plain functions over a dict. Raise errors here and **don't print**. The menu decides how to show them.
```python
if amount < MIN_WITHDRAW:
    raise ValueError(f"Minimum withdrawal is {MIN_WITHDRAW}.")
```

### Step 2 · `bank/statements.py`
`f"${amount:,.2f}"` gives `$1,234.50`. For the history lines, pick the sign from the kind: `"+" if kind == "deposit" else "-"`.

### Step 3 · `bank/__init__.py`
```python
from .accounts import MAX_WITHDRAW, MIN_WITHDRAW, deposit, open_account, withdraw
from .statements import format_money, statement

__all__ = [...]
```
The leading dot means "from this package". Now `main.py` can write `from bank import deposit`, without knowing which file it lives in.

### Step 4 · `main.py`
A `while True` menu. Wrap the bank calls:
```python
try:
    withdraw(account, amount)
except ValueError as err:
    print(f"Error: {err}")
```
(`try/except` gets a full lesson in M8. This is all you need for now.)

### Step 5 · The guard
`if __name__ == "__main__": main()` is what lets the tests import `main.py` without starting the menu.

> In the browser playground, each file is a tab. They're all saved and run together.
