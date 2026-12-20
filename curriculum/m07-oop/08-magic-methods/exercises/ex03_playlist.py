"""Exercise 3 · A container class

Make `Playlist(name)` behave like a collection of song titles:

    add(song)        append a title
    len(p)           number of songs
    "x" in p         membership (case-insensitive!)
    p[0]             indexing (and slicing) like a list
    bool(p)          False when empty (you get this free from __len__)
    __repr__         "Playlist('Road trip', 3 songs)"
"""


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    # TODO
