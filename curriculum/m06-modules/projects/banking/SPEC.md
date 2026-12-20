---
title: Banking program
summary: A multi-file app. A `bank` package (accounts + statements) behind a clean `__init__.py`, and a menu-driven `main.py` that imports it.
runtime: browser
skills: [packages, relative imports, __init__ re-exports, __main__ guard, raising errors, dicts]
---

## Goal

Grow the original `classobj__bank.py` (from M7's originals) into a small, properly structured program. You'll rebuild it with classes in M7, but here **the structure** is the point:

```text
banking/
├── main.py              # the menu (input/print lives ONLY here)
└── bank/
    ├── __init__.py      # re-exports the public API
    ├── accounts.py      # open_account, deposit, withdraw + the limits
    └── statements.py    # format_money, statement
```

## Requirements

**`bank/accounts.py`**: an account is a dict `{"owner": str, "balance": float, "history": [(kind, amount), ...]}`.

1. `MIN_WITHDRAW = 100` and `MAX_WITHDRAW = 100_000`, the limits from the original file.
2. `open_account(owner, balance=0)` returns a new account. A negative opening balance raises `ValueError("Opening balance can't be negative.")`.
3. `deposit(account, amount)` adds money and records `("deposit", amount)`. If `amount <= 0` it raises `ValueError("Deposit must be positive.")`.
4. `withdraw(account, amount)` checks these rules in this order:
   - below the minimum → `ValueError("Minimum withdrawal is 100.")`
   - above the maximum → `ValueError("Maximum withdrawal is 100000.")`
   - more than the balance → `ValueError("Insufficient funds.")`

   Otherwise it subtracts the amount and records `("withdraw", amount)`.

**`bank/statements.py`**

5. `format_money(amount)` returns `"$1,234.50"`: thousands separators and 2 decimals.
6. `statement(account)` returns these lines, joined by `\n`:
   - `Statement for <owner>`
   - one line per history entry: `+$1,000.00 deposit` or `-$500.00 withdraw`
   - `Balance: $10,500.00`

**`bank/__init__.py`**

7. Re-exports `open_account`, `deposit`, `withdraw`, `statement`, `format_money`, `MIN_WITHDRAW` and `MAX_WITHDRAW` using **relative imports**, and lists them in `__all__`.

**`main.py`**

8. `parse_amount(text)` returns a positive number rounded to 2 decimals, or `None`.
9. `run(account)` loops on the menu `1) Balance  2) Deposit  3) Withdraw  4) Statement  5) Exit` with the prompt `"Choose: "`.
   - Deposit and withdraw ask `"Amount: "`.
   - A bad amount prints `Please enter a positive number.`
   - A `ValueError` from the bank prints `Error: <message>`.
   - Balance prints `Balance: <money>`, and Statement prints the statement.
   - An unknown choice prints `Unknown option.` Exit prints `Goodbye!`
10. `main()` opens an account for `"You"` with 10000 and calls `run`, behind the `__main__` guard.

## Example session

```text
1) Balance  2) Deposit  3) Withdraw  4) Statement  5) Exit
Choose: 3
Amount: 25
Error: Minimum withdrawal is 100.
1) Balance  2) Deposit  3) Withdraw  4) Statement  5) Exit
Choose: 3
Amount: 500
1) Balance  2) Deposit  3) Withdraw  4) Statement  5) Exit
Choose: 4
Statement for You
-$500.00 withdraw
Balance: $9,500.00
1) Balance  2) Deposit  3) Withdraw  4) Statement  5) Exit
Choose: 5
Goodbye!
```

## Stretch goals

- Add `transfer(source, target, amount)` in a new `bank/transfers.py`, and export it.
- Save and load accounts as JSON (M9).
- Rewrite `accounts.py` with an `Account` class after M7. `main.py` shouldn't need to change much. That's the payoff of a clean package API.
