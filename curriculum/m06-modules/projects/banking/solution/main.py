"""Banking menu: the only file that uses input() and print()."""

from bank import deposit, format_money, open_account, statement, withdraw

MENU = "1) Balance  2) Deposit  3) Withdraw  4) Statement  5) Exit"


def parse_amount(text):
    try:
        amount = round(float(text), 2)
    except ValueError:
        return None
    return amount if amount > 0 else None


def run(account):
    actions = {"2": deposit, "3": withdraw}
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            print(f"Balance: {format_money(account['balance'])}")
        elif choice in actions:
            amount = parse_amount(input("Amount: "))
            if amount is None:
                print("Please enter a positive number.")
                continue
            try:
                actions[choice](account, amount)
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "4":
            print(statement(account))
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Unknown option.")


def main():
    run(open_account("You", 10000))


if __name__ == "__main__":
    main()
