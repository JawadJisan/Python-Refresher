# Two names, one object
scores = [90, 85]
same_scores = scores
same_scores.append(70)
print(scores)                    # [90, 85, 70], because both names point at the same list
print(scores is same_scores)     # True: identical object

# Rebinding a name doesn't affect the other name
count = 10
other = count
other = other + 1
print(count, other)              # 10 11 (ints are immutable; `other` now points at a new int)

# id() shows an object's identity (like a memory address)
print(id(scores) == id(same_scores))
