"""Exercise 5 · Items that survive removal

`drop_short(words, min_len)` should remove, IN PLACE, every word shorter
than min_len:

    words = ["a", "b", "tree", "c", "d"]
    drop_short(words, 2)
    words  -> ["tree"]           but you get ["b", "tree", "d"]

Removing from a list while looping over it shifts the items, so the loop
skips the one after each removal. Fix it (hint: build the kept list, then
replace the contents with words[:] = ...).
"""


def drop_short(words, min_len):
    for word in words:
        if len(word) < min_len:
            words.remove(word)
