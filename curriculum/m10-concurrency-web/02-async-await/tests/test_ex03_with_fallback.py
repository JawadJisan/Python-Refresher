import asyncio
import time

import pytest

from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex03_with_fallback")


def make_ask(delay):
    async def ask(prompt):
        await asyncio.sleep(delay)
        return f"echo: {prompt}"

    return ask


def test_fast_answer():
    result = asyncio.run(ex.ask_with_fallback(make_ask(0.01), "hi", 0.5, "sorry"))
    assert result == "echo: hi"


def test_slow_answer_uses_fallback_quickly():
    start = time.perf_counter()
    result = asyncio.run(ex.ask_with_fallback(make_ask(2), "hi", 0.1, "sorry"))
    assert result == "sorry"
    assert time.perf_counter() - start < 0.5


def test_other_errors_propagate():
    async def broken(prompt):
        raise ValueError("bad prompt")

    with pytest.raises(ValueError):
        asyncio.run(ex.ask_with_fallback(broken, "hi", 1, "sorry"))
