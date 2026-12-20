import textwrap

text = ("Python's standard library has a module for nearly everything, including "
        "wrapping long paragraphs so they fit nicely inside a terminal window.")
print(textwrap.fill(text, width=40))
print(textwrap.shorten(text, width=45, placeholder="..."))

def usage():
    return textwrap.dedent("""\
        Usage:
          app run     start the server
          app test    run the tests""")

print(usage())

name, age = "Ada", 36
print("%s is %d" % (name, age))          # printf style (legacy, used by logging)
print("{} is {}".format(name, age))      # .format() (legacy)
print("{:.2f}".format(3.14159))          # same spec language
