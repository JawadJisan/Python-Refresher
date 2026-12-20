"""Exercise 1 · Define a contract"""

from abc import ABC, abstractmethod


class Storage(ABC):
    @abstractmethod
    def save(self, key, value): ...

    @abstractmethod
    def load(self, key): ...

    def load_or(self, key, default):
        try:
            return self.load(key)
        except KeyError:
            return default


class MemoryStorage(Storage):
    def __init__(self):
        self._data = {}

    def save(self, key, value):
        self._data[key] = value

    def load(self, key):
        return self._data[key]
