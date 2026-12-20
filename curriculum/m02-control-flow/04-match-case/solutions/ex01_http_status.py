"""Exercise 1 · HTTP status groups"""


def status_text(code):
    match code:
        case 200 | 201:
            return "success"
        case 301 | 302:
            return "redirect"
        case 401 | 403:
            return "denied"
        case 404:
            return "not found"
        case _:
            return "unknown"
