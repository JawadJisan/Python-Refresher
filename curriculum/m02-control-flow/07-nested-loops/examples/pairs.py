people = ["Ada", "Bo", "Cy", "Di"]
count = 0
for i in range(len(people)):
    for j in range(i + 1, len(people)):    # each pair once, nobody with themselves
        print(people[i], "shakes hands with", people[j])
        count += 1
print(count, "handshakes")                 # n * (n - 1) / 2 = 6

nums = [8, 12, 20]
print(all(n % 2 == 0 for n in nums))       # True: every number is even
