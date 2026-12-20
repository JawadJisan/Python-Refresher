"""Exercise 5 · Mask email addresses"""

import re


def mask_emails(text):
    return re.sub(r"\b([\w.+-])[\w.+-]*@", r"\1***@", text)
