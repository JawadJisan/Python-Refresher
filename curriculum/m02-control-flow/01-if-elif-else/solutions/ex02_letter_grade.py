"""Exercise 2 · Letter grade"""


def letter_grade(score):
    if not 0 <= score <= 100:
        raise ValueError("score must be 0-100")
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    return "F"
