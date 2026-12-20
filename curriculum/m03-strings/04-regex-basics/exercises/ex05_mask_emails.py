"""Exercise 5 · Mask email addresses

Write `mask_emails(text)` that hides the user part of each email address,
keeping only its first character followed by "***":

    mask_emails("Contact ada.l@example.com or bob@test.org")
    -> "Contact a***@example.com or b***@test.org"

Treat the user part as letters, digits, dots, underscores, plus and minus.
Hint: re.sub with a group and \\1 in the replacement.
"""

import re


def mask_emails(text):
    # TODO
    pass
