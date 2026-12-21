"""Exercise 1 · Cases for @pytest.mark.parametrize

`word_count(text)` returns {word: count}. Words are split on any
whitespace, lower-cased, and stripped of the punctuation . , ! ? at
either end. Tokens that are only punctuation don't count:

    word_count("The cat. the CAT!")  -> {"the": 2, "cat": 2}
    word_count("  ")                 -> {}

Fill CASES with at least 4 (text, expected) pairs. The test feeds them to
@pytest.mark.parametrize against the real word_count, and also checks
that your cases catch broken versions (case-sensitive, punctuation kept,
splitting on " " only, counting every word once).
"""

CASES = [
    # ("text", {"word": count}),
]
