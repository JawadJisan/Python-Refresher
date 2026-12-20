# Each snippet fails on purpose. We catch the error so the script keeps going
# and print the same "Type: message" you'd see on a traceback's last line.

snippets = [
    'print(usernme)',            # typo
    '"Age: " + 30',              # str + int
    'int("abc")',                # bad value
    '[1, 2, 3][10]',             # past the end
    '{"name": "Ada"}["price"]',  # missing key
    'None.upper()',              # no such attribute
    '10 / 0',
]

for code in snippets:
    try:
        eval(code)
    except Exception as error:
        print(f"{code:<28} -> {type(error).__name__}: {error}")
