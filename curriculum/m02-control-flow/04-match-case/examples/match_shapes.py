for line in ["go north", "take lamp key", "look", "dance"]:
    match line.split():
        case ["go", direction]:
            print(f"You walk {direction}.")
        case ["take", *items]:
            print(f"You take: {', '.join(items)}")
        case ["look"]:
            print("You see a dusty room.")
        case _:
            print(f"I don't understand {line!r}")

shapes = [{"type": "circle", "r": 2}, {"type": "rect", "w": 3, "h": 4}, {"type": "blob"}]
for shape in shapes:
    match shape:
        case {"type": "circle", "r": r}:
            print("circle area", round(3.14159 * r * r, 2))
        case {"type": "rect", "w": w, "h": h}:
            print("rect area", w * h)
        case _:
            print("unknown shape", shape)
