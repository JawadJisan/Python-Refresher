nums = [10, 15, 20]
nums.append(25)
nums.extend([30, 35])
nums.insert(0, 5)
print(nums)                     # [5, 10, 15, 20, 25, 30, 35]

last = nums.pop()               # returns the removed item
print(last, nums)
nums.remove(15)                 # first occurrence, by value
if 500 in nums:                 # remove raises ValueError if missing
    nums.remove(500)
print(nums.index(20), nums.count(10), len(nums))

result = nums.sort(reverse=True)
print(result, nums)             # None [30, 25, 20, 10, 5]: sorted in place
print(nums[-1:-4:-1], nums[-3:])
