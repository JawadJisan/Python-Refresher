"""Exercise 1 · Cases for @pytest.mark.parametrize"""

CASES = [
    ("The cat. the CAT!", {"the": 2, "cat": 2}),  # case + punctuation + repeats
    ("one  two\tthree\n", {"one": 1, "two": 1, "three": 1}),  # any whitespace
    ("", {}),
    ("Wait... what?! ?", {"wait": 1, "what": 1}),  # punctuation-only token
]
