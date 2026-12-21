"""Exercise 3 · A fake for the network

`describe(city)` uses WeatherClient, which would call a real API (here it
just refuses, like the network in a test should). Don't change describe or
WeatherClient. Write `FakeWeatherClient` so tests can swap it in with
monkeypatch:

    fake = FakeWeatherClient({"Dhaka": 31.4, "Oslo": -3})
    fake.current_temp("Dhaka")   -> 31.4
    fake.calls                   -> ["Dhaka"]      (every city asked, in order)
    fake.current_temp("Paris")   -> LookupError("no data for 'Paris'")
"""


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
    # TODO: __init__(self, temps), current_temp(self, city), a calls list
    pass
