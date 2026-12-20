def describe(status):
    match status:
        case 200 | 201:
            return "success"
        case 301 | 302:
            return "redirect"
        case 404:
            return "not found"
        case _:
            return "unknown"


for code in [200, 302, 404, 418]:
    print(code, describe(code))

# The trap: a bare name CAPTURES instead of comparing
OK = 200
match 404:
    case OK:                       # binds OK = 404, so it always matches!
        print("this runs for 404 :(", OK)
