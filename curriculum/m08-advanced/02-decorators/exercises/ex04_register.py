"""Exercise 4 · A registering decorator (how @app.get works)

Write a tiny router. `Router` keeps a dict `routes` of path -> handler.
`router.get(path)` returns a decorator that stores the function under path
and returns the function UNCHANGED. `router.handle(path)` calls the handler,
or returns "404 Not Found".

    router = Router()

    @router.get("/")
    def home():
        return "Welcome"

    router.handle("/")      -> "Welcome"
    router.handle("/nope")  -> "404 Not Found"
"""


class Router:
    def __init__(self):
        self.routes = {}

    # TODO: get(path) and handle(path)
