"""Weight converter: reference solution."""

KG_PER_LB = 0.45359237


def convert_weight(value, unit):
    unit = unit.strip().lower()
    if unit in ("kg", "k"):
        return round(value / KG_PER_LB, 2), "lb"
    if unit in ("lb", "l"):
        return round(value * KG_PER_LB, 2), "kg"
    raise ValueError(f"Unknown unit: {unit}")


def main():
    weight = float(input("Weight: "))
    unit_text = input("Unit (kg/lb): ")
    try:
        value, unit = convert_weight(weight, unit_text)
    except ValueError:
        print(f"Unknown unit: {unit_text}")
        return
    print(f"Your weight is {value:.2f} {unit}.")


if __name__ == "__main__":
    main()
