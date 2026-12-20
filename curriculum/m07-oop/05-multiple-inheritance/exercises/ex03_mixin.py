"""Exercise 3 · A JSON mixin

Write `JsonMixin` with:

    to_dict()   returns a copy of the instance's attributes (vars(self)),
                skipping names that start with "_"
    to_json()   json.dumps(self.to_dict(), sort_keys=True)

Then make `Product` use it, so:

    Product("pen", 1.5).to_json() -> '{"name": "pen", "price": 1.5}'
"""

import json


class JsonMixin:
    pass  # TODO


class Product:  # TODO: mix JsonMixin in
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self._cache = {}
