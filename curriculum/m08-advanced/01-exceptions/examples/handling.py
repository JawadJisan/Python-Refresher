def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("can't divide by zero")
        return None
    except TypeError as err:
        print("wrong types:", err)
        return None
    else:
        print("division ok")
        return result
    finally:
        print("finally always runs")


print(safe_divide(45, 9))
print(safe_divide(45, 0))
print(safe_divide("45", 9))

try:
    result = 45 / zero  # noqa: F821  (a typo a bare except would hide)
except ZeroDivisionError:
    print("division problem")
except NameError as err:
    print("a real bug, not a math problem:", err)
