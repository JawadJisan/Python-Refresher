"""Exercise 4 · Read hints at runtime (how FastAPI/Pydantic start)"""

import functools
import inspect
from typing import get_type_hints


def checked(func):
    signature = inspect.signature(func)
    hints = get_type_hints(func)

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        bound = signature.bind(*args, **kwargs)
        for param, value in bound.arguments.items():
            expected = hints.get(param)
            if isinstance(expected, type) and not isinstance(value, expected):
                raise TypeError(f"{param} must be {expected.__name__}, got {value!r}")
        return func(*args, **kwargs)

    return wrapper
