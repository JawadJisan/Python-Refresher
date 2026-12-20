"""Exercise 1 · Computed properties

Write a class `Temperature` that stores degrees Celsius and exposes:

    celsius         a property with a setter; values below -273.15 raise ValueError
    fahrenheit      a property computed from celsius (c * 9/5 + 32) WITH a setter
                    that converts back and stores celsius
    kelvin          read-only property (c + 273.15)

    t = Temperature(100); t.fahrenheit -> 212.0
    t.fahrenheit = 32;    t.celsius -> 0.0
"""


class Temperature:
    pass  # TODO
