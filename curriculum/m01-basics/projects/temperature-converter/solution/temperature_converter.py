"""Temperature converter: reference solution."""


def c_to_f(celsius):
    return celsius * 9 / 5 + 32


def f_to_c(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def convert(temp, unit):
    unit = unit.strip().upper()
    if unit == "C":
        return round(c_to_f(temp), 1), "F"
    if unit == "F":
        return round(f_to_c(temp), 1), "C"
    raise ValueError(f"Unknown unit: {unit}")


def main():
    temp = float(input("Temperature: "))
    unit_text = input("Unit (C/F): ")
    try:
        value, other = convert(temp, unit_text)
    except ValueError:
        print(f"Unknown unit: {unit_text}")
        return
    print(f"{temp:.1f}°{unit_text.strip().upper()} is {value:.1f}°{other}")


if __name__ == "__main__":
    main()
