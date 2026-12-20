"""Exercise 4 · A to-do list object

Write a class `TodoList`:

    TodoList(owner)            items start empty (a list of dicts)
    add(title)                 append {"title": title, "done": False}; return its index
    complete(index)            mark that item done (IndexError if out of range)
    pending()                  list of titles not done yet
    progress()                 "<done>/<total> done"

    t = TodoList("Ada"); t.add("learn OOP"); t.add("build app"); t.complete(0)
    t.pending() -> ["build app"];  t.progress() -> "1/2 done"
"""


class TodoList:
    pass  # TODO
