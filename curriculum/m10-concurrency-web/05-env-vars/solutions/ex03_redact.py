"""Exercise 3 · Never log a key"""


def mask(secret):
    if not secret:
        return ""
    if len(secret) < 12:
        return "****"
    return f"{secret[:4]}…{secret[-4:]}"


def redact(text, secrets):
    for secret in sorted(filter(None, secrets), key=len, reverse=True):
        text = text.replace(secret, mask(secret))
    return text
