"""Tests are plain functions that use assert. Run this file to let pytest run them."""

import pytest


def add_tax(price, rate=0.2):
    if price < 0:
        raise ValueError(f"price can't be negative: {price}")
    return round(price * (1 + rate), 2)


def test_adds_twenty_percent():
    assert add_tax(100) == 120


def test_custom_rate():
    assert add_tax(50, rate=0.1) == 55


def test_rejects_negative_prices():
    with pytest.raises(ValueError, match="negative"):
        add_tax(-1)


def test_floats_need_approx():
    total = 0.1 + 0.2
    assert total != 0.3                      # the classic float surprise
    assert total == pytest.approx(0.3)       # compares with a tiny tolerance


if __name__ == "__main__":
    # Normally: put these in test_prices.py and run `uv run pytest`.
    raise SystemExit(pytest.main([__file__, "-v", "-p", "no:cacheprovider"]))
