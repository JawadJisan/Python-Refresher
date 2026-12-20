def describe(temperature):
    # Everything indented under `def ...:` is the function body
    if temperature > 30:
        # Indented again: inside the `if`
        message = "hot"
    else:
        message = "comfortable"
    return f"It is {message} today"  # back to the function level


print(describe(35))
print(describe(22))
