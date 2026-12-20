for n in range(1, 11):
    if n % 2 == 0:
        continue          # skip evens
    if n > 7:
        break             # stop entirely
    print(n)              # 1 3 5 7

lines = ["# config", "", "host = localhost", "  ", "port = 8080"]
for line in lines:
    if not line.strip() or line.startswith("#"):
        continue
    print("setting:", line)
