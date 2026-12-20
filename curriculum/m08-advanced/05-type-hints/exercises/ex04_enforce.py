"""Exercise 4 · Read hints at runtime (how FastAPI/Pydantic start)

Hints aren't enforced, but code can READ them. Write a decorator `checked`
that, on every call, checks each argument whose annotation is a plain class
(int, str, float, bool, list, dict ...) with isinstance and raises
TypeError(f"{param} must be {type.__name__}, got {value!r}") on a mismatch.
Annotations that aren't plain classes (like list[int] or int | None) are
skipped. Parameters without hints are skipped.

    @checked
    def repeat(text: str, times: int) -> str: ...

    repeat("hi", 2)     -> works
    repeat("hi", "2")   -> TypeError: times must be int, got '2'

Tools: inspect.signature(func).bind(*args, **kwargs) gives you
.arguments (a dict param -> value); typing.get_type_hints(func) gives hints;
isinstance(hint, type) tells you whether a hint is a plain class.
"""

import functools
import inspect
from typing import get_type_hints


def checked(func):
    # TODO
    pass
