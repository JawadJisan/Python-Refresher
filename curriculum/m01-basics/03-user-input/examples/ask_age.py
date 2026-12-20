from datetime import date


def age_from_year(birth_year: int, current_year: int) -> int:
    return current_year - birth_year


def main():
    name = input("What's your name? ").strip().title()
    birth_year = int(input("Which year were you born? "))
    age = age_from_year(birth_year, date.today().year)
    print(f"Hi {name}, you turn {age} this year.")


main()
