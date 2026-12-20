"""Exercise 2 · Parse a record"""


def parse_record(line):
    name, age, city = [part.strip() for part in line.split(",")]
    return {"name": name, "age": int(age), "city": city}
