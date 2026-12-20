"""Exercise 2 · An append-only journal

Write two functions:

    add_entry(path, text)   APPEND one line "<n>. <text>" where n is the
                            number of existing entries + 1 (create the file
                            if it doesn't exist)
    read_entries(path)      list of the entry texts WITHOUT numbers or
                            newlines ([] if the file doesn't exist)

    add_entry(p, "learned pathlib"); add_entry(p, "wrote tests")
    file: "1. learned pathlib\n2. wrote tests\n"
    read_entries(p) -> ["learned pathlib", "wrote tests"]
"""


def add_entry(path, text):
    # TODO
    pass


def read_entries(path):
    # TODO
    pass
