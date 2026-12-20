def full_name(first, last, title=""):
    name = f"{first} {last}"
    return f"{title} {name}" if title else name


print(full_name("Jawad", "Jisan"))
print(full_name(last="Jisan", first="Jawad"))          # keyword order is free
print(full_name("Ada", "Lovelace", title="Countess"))


def export(rows, *, header=True, sep=","):             # keyword-only after *
    lines = [sep.join(rows[0])] if header else []
    lines += [sep.join(r) for r in rows[1:]]
    return "\n".join(lines)


table = [["name", "age"], ["ada", "36"]]
print(export(table, sep=";"))
try:
    export(table, False)                               # positional flag refused
except TypeError as err:
    print("TypeError:", err)
