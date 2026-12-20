print("it's fine")              # double quotes avoid escaping the apostrophe
print('say "hi"')
print('it\'s escaped')
print("tab\there, newline\nhere")
print(r"C:\new\table")          # raw string: backslashes stay
poem = """Roses are red,
  strings are immutable."""
print(poem)

s = "hello"
s.upper()                       # returns a new string... which we ignore
print(s)                        # hello
s = s.upper()
print(s)                        # HELLO
