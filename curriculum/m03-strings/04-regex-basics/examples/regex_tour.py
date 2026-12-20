import re

log = "2026-12-01 ERROR db timeout; 2026-12-02 WARN slow query #perf #db"

print(re.findall(r"#(\w+)", log))                      # ['perf', 'db']
print(re.findall(r"(\d{4})-(\d{2})-(\d{2})", log))     # list of tuples (groups only)

m = re.search(r"(?P<level>ERROR|WARN) (?P<msg>[^;]+)", log)
if m:
    print(m["level"], "->", m["msg"])

print(re.sub(r"\s+", " ", "too    many \n spaces").strip())
print(bool(re.fullmatch(r"\d{3}", "123")), bool(re.fullmatch(r"\d{3}", "1234")))
print(re.match(r"\d+", "12abc"))                        # matches at the START only!

print(repr("\b"), repr(r"\b"))                          # backspace vs word boundary
