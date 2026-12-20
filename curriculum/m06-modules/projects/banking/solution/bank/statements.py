"""Statements: turn an account into text."""


def format_money(amount):
    return f"${amount:,.2f}"


def statement(account):
    lines = [f"Statement for {account['owner']}"]
    for kind, amount in account["history"]:
        sign = "+" if kind == "deposit" else "-"
        lines.append(f"{sign}{format_money(amount)} {kind}")
    lines.append(f"Balance: {format_money(account['balance'])}")
    return "\n".join(lines)
