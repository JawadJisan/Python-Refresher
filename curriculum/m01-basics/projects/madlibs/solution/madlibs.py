"""Madlibs: reference solution."""


def build_story(adjective, noun, verb, place):
    adjective = adjective.strip().lower()
    noun = noun.strip().lower()
    verb = verb.strip().lower()
    place = place.strip().title()
    return (
        f"Today I went to a very {adjective} place called {place}.\n"
        f"I saw a {noun} that started to {verb} right in front of me!\n"
        f"It was the most {adjective} day ever."
    )


def main():
    adjective = input("Adjective: ")
    noun = input("Noun: ")
    verb = input("Verb: ")
    place = input("Place: ")
    print()
    print(build_story(adjective, noun, verb, place))


if __name__ == "__main__":
    main()
