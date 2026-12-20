# Calculator: step by step

Test as you go: `uv run pytest curriculum/m02-control-flow/projects/calculator`

### Step 1 · `calculate` with match
```python
match op:
    case "+":
        return a + b
    case "*" | "x":
        ...
```
End with `case _:` and `raise ValueError(...)`.

### Step 2 · Division
`a / b` already raises `ZeroDivisionError` when `b == 0`, so you don't need special code. `main()` will catch it.

### Step 3 · `format_number`
If `x == int(x)`, return `str(int(x))`. Otherwise `round(x, 4)` and convert to a string: `str(round(0.30000000000000004, 4))` is `"0.3"`.

<details><summary>Hint: why not just f"{x:.4f}"?</summary>

`f"{0.3:.4f}"` gives `"0.3000"`. The spec wants trailing zeros removed. `round()` + `str()` does that for you, or use `f"{x:.4f}".rstrip("0").rstrip(".")`.
</details>

### Step 4 · `main()`
Read the three inputs and convert the numbers with `float(...)`. Then wrap the call:

```python
try:
    result = calculate(a, op, b)
except ZeroDivisionError:
    print("Can't divide by zero")
    return
except ValueError as err:
    print(err)
    return
print(f"= {format_number(result)}")
```

`try`/`except` gets its own lesson in M8. For now, read it as "if this line fails with X, do Y instead".
