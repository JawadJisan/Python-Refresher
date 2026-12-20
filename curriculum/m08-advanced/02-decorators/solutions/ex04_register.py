"""Exercise 4 · A registering decorator (how @app.get works)"""


class Router:
    def __init__(self):
        self.routes = {}

    def get(self, path):
        def decorator(func):
            self.routes[path] = func
            return func

        return decorator

    def handle(self, path):
        handler = self.routes.get(path)
        return handler() if handler else "404 Not Found"
