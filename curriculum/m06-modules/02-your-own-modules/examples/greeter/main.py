import greetings                    # runs greetings.py top to bottom (once)
from greetings import greet         # already loaded: no second "loading..." line

print(greet("Ada"))
print(greetings.greet("Bo"))
print("main.py's __name__ is", repr(__name__))
