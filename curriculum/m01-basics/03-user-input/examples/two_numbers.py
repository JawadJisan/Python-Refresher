# Simulating one line of input so this runs without typing:
line = "  12 30 "

a_text, b_text = line.split()   # split on whitespace -> ["12", "30"]
a, b = int(a_text), int(b_text)
print(a + b)                    # 42

# With real input it would be:
# a, b = map(int, input("Two numbers: ").split())
