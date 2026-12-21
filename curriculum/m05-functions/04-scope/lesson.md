---
title: Scope (LEGB)
summary: Where names live. Local, Enclosing, Global, Built-in, plus why assigning inside a function hides the global, and closures.
runtime: browser
originals: [basics__scope.py]
requires: [functions/def-and-return]
---

## The idea

When Python looks up a name, it searches four scopes in order, **LEGB**:

1. **L**ocal: names assigned inside the current function
2. **E**nclosing: names in any outer function (for nested functions)
3. **G**lobal: names at the top level of the module
4. **B**uilt-in: `len`, `print`, `sum`, and so on

The key rule: **if a function assigns to a name anywhere in its body, that name is local for the whole function.** Reading a global works fine. Doing `balance = balance - price` inside a function raises `UnboundLocalError`, because `balance` is local there and not yet set.

- `global balance` lets a function rebind a module-level name. It works, but it's a design smell: pass values in and **return** results instead.
- `nonlocal count` rebinds a name in the **enclosing** function. That's how closures keep state.
- A **closure** is an inner function that remembers variables from the function that created it, even after that outer function has returned.
- **Mutating** is not assigning. `items.append(x)` on a global list works without `global`, because the name is never rebound.
- Loops and `if` blocks do **not** create scopes. A variable set inside a `for` is still there after the loop.

## JS → Python

| JS | Python |
|---|---|
| `let`/`const` are block-scoped | no block scope; only functions (and modules, classes) create scopes |
| assigning an outer variable just works | needs `global` / `nonlocal`, or else it's a new local |
| closures capture variables | same, with `nonlocal` to reassign |
| `globalThis.x` | module globals; `import builtins` for built-ins |
| shadowing `Array` breaks things | shadowing `list`, `sum` or `id` breaks the built-in (ruff rule A001 warns) |

## Examples

[▶ examples/scope.py](examples/scope.py)

[▶ examples/closures.py](examples/closures.py)

## Common mistakes

- **`UnboundLocalError: cannot access local variable 'balance'`.** You assigned to a global name inside a function. Pass it in and return the new value.
- **Reaching for `global` to "fix" it.** The function then depends on hidden state and is hard to test. The original `buyThings` needs `global balance` to work at all, and the fix is to return the new balance.
- **Shadowing built-ins:** `list = [1, 2]` and then later `list("abc")` gives `TypeError: 'list' object is not callable`.
- **Late binding in closures made in a loop:** `[lambda: i for i in range(3)]` all return `2`. Bind the value with a default argument: `lambda i=i: i`.

## Teach it

- Run the original `buyThings` without the `global` line and read the UnboundLocalError together. Then refactor it to `buy(balance, price) -> new_balance` and compare how easy each is to test.
- Draw LEGB as nested boxes on the board, and trace where `len` is found.
- A closure-based counter (`make_counter()`) is the gateway to understanding decorators in M8.
