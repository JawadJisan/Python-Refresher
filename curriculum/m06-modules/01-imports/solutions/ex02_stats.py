"""Exercise 2 · Summary statistics"""

import statistics


def summary(numbers):
    if len(numbers) < 2:
        raise ValueError("need at least two numbers")
    return {
        "mean": round(statistics.mean(numbers), 2),
        "median": round(statistics.median(numbers), 2),
        "stdev": round(statistics.stdev(numbers), 2),
    }
