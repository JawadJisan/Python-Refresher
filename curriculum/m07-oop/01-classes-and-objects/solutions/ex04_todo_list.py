"""Exercise 4 · A to-do list object"""


class TodoList:
    def __init__(self, owner):
        self.owner = owner
        self.items = []

    def add(self, title):
        self.items.append({"title": title, "done": False})
        return len(self.items) - 1

    def complete(self, index):
        self.items[index]["done"] = True

    def pending(self):
        return [item["title"] for item in self.items if not item["done"]]

    def progress(self):
        done = sum(item["done"] for item in self.items)
        return f"{done}/{len(self.items)} done"
