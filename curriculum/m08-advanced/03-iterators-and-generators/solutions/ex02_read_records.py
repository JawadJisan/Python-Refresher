"""Exercise 2 · Stream and filter lines lazily"""


def parse_log(lines):
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        date, level, message = line.split(" ", 2)
        yield {"date": date, "level": level, "message": message}


def errors(lines):
    for record in parse_log(lines):
        if record["level"] == "ERROR":
            yield record["message"]
