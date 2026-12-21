"""Exercise 4 · A helper with a readable failure message"""

from collections import Counter


def assert_same_items(actual, expected):
    missing = sorted((Counter(expected) - Counter(actual)).elements())
    unexpected = sorted((Counter(actual) - Counter(expected)).elements())
    parts = []
    if missing:
        parts.append(f"missing: {missing}")
    if unexpected:
        parts.append(f"unexpected: {unexpected}")
    if parts:
        raise AssertionError(" | ".join(parts))
