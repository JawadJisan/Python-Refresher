"""messy.py after `ruff check --fix`, a few manual fixes and `ruff format`."""


def add_score(name: str, score: int, scores: dict[str, list[int]] | None = None):
    if scores is None:
        scores = {}
    scores.setdefault(name, []).append(score)
    return scores


def best(scores: dict[str, list[int]], name: str | None = None) -> int | None:
    if name is None:
        return max(max(values) for values in scores.values())
    try:
        return max(scores[name])
    except KeyError:
        return None


print(f"best: {best(add_score('ada', 90))}")
