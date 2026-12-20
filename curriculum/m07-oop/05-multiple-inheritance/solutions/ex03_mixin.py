"""Exercise 3 · A JSON mixin"""

import json


class JsonMixin:
    def to_dict(self):
        return {k: v for k, v in vars(self).items() if not k.startswith("_")}

    def to_json(self):
        return json.dumps(self.to_dict(), sort_keys=True)


class Product(JsonMixin):
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self._cache = {}
