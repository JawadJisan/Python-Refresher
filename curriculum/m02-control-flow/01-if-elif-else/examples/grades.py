def letter(score):
    if not 0 <= score <= 100:       # chained comparison = range check
        return "invalid"
    if score >= 90:                 # most specific first
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"


for s in [95, 85, 72, 40, 120]:
    print(s, "->", letter(s))
