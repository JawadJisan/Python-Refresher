"""Exercise 3 · Pull dates out of text"""

import re


def extract_dates(text):
    dates = []
    for year, month, day in re.findall(r"\b(\d{4})-(\d{2})-(\d{2})\b", text):
        dates.append((int(year), int(month), int(day)))
    return dates
