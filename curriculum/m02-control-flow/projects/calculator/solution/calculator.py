"""Calculator: reference solution."""


def calculate(a, op, b):
    match op:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*" | "x":
            return a * b
        case "/" | "÷":
            return a / b
        case _:
            raise ValueError(f"Unknown operator: {op}")


def format_number(x):
    if x == int(x):
        return str(int(x))
    return str(round(x, 4))


def main():
    a = float(input("First number: "))
    op = input("Operator (+ - * /): ").strip()
    b = float(input("Second number: "))
    try:
        result = calculate(a, op, b)
    except ZeroDivisionError:
        print("Can't divide by zero")
        return
    except ValueError as err:
        print(err)
        return
    print(f"= {format_number(result)}")


if __name__ == "__main__":
    main()
