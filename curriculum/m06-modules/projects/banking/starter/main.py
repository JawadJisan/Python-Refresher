"""Banking menu: the only file that uses input() and print()."""

from bank import deposit, format_money, open_account, statement, withdraw

MENU = "1) Balance  2) Deposit  3) Withdraw  4) Statement  5) Exit"


def parse_amount(text):
    # TODO
    pass


def run(account):
    # TODO
    pass


def main():
    run(open_account("You", 10000))


if __name__ == "__main__":
    main()
