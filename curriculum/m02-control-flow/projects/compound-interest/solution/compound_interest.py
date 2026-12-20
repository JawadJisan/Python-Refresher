"""Compound interest: reference solution."""


def future_value(principal, rate_percent, years, per_year=1):
    rate = rate_percent / 100 / per_year
    return round(principal * (1 + rate) ** (per_year * years), 2)


def growth_table(principal, rate_percent, years):
    table = []
    for year in range(1, years + 1):
        table.append((year, future_value(principal, rate_percent, year)))
    return table


def ask_positive(prompt):
    while True:
        text = input(prompt)
        try:
            value = float(text)
        except ValueError:
            print("Please enter a number.")
            continue
        if value > 0:
            return value
        print("Must be greater than zero.")


def main():
    principal = ask_positive("Principal: $")
    rate = ask_positive("Rate (%): ")
    years = int(ask_positive("Years: "))
    for year, balance in growth_table(principal, rate, years):
        print(f"Year {year}: ${balance:,.2f}")
    print(f"Balance after {years} years: ${future_value(principal, rate, years):,.2f}")


if __name__ == "__main__":
    main()
