"""Exercise 3 · A fake for the network"""


class WeatherClient:
    def current_temp(self, city):
        raise RuntimeError("tests must not use the network")


def describe(city):
    temp = WeatherClient().current_temp(city)
    if temp >= 30:
        feel = "hot"
    elif temp >= 15:
        feel = "mild"
    else:
        feel = "cold"
    return f"{city}: {temp:.0f}°C, {feel}"


class FakeWeatherClient:
    def __init__(self, temps):
        self.temps = dict(temps)
        self.calls = []

    def current_temp(self, city):
        self.calls.append(city)
        if city not in self.temps:
            raise LookupError(f"no data for {city!r}")
        return self.temps[city]
