import itertools


def countdown(n):
    print("  (generator starts)")
    while n > 0:
        yield n
        n -= 1
    print("  (generator done)")


gen = countdown(3)            # nothing printed yet: the body hasn't started
print(next(gen))              # runs until the first yield
print(list(gen))              # the rest
print(list(gen))              # [] : exhausted


def fetch_pages():            # a fake paginated API
    pages = [["a", "b"], ["c"], ["d", "e"]]
    for number, page in enumerate(pages, start=1):
        print(f"  fetching page {number}")
        yield from page


for item in itertools.islice(fetch_pages(), 3):   # stops early: page 3 never fetched
    print(item)

evens = (n for n in itertools.count() if n % 2 == 0)
print(list(itertools.islice(evens, 5)))
print(list(itertools.batched("ABCDEFG", 3)), list(itertools.pairwise([1, 4, 9])))
print(list(itertools.accumulate([5, 10, -3])))
