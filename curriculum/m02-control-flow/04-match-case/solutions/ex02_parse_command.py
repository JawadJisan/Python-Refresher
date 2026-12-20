"""Exercise 2 · Text adventure commands"""


def parse_command(text):
    match text.split():
        case ["go", direction]:
            return f"Going {direction}"
        case ["take", first, *rest]:
            return f"Taking {', '.join([first, *rest])}"
        case ["look"]:
            return "You look around"
        case ["quit" | "exit"]:
            return "Bye"
        case _:
            return "Unknown command"
