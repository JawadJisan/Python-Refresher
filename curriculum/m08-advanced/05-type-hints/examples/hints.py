from collections.abc import Callable
from typing import Literal, TypedDict, get_type_hints


class User(TypedDict):
    name: str
    age: int
    email: str | None


Method = Literal["GET", "POST"]


def request(method: Method, url: str, retries: int = 0) -> dict[str, str]:
    return {"method": method, "url": url}


def apply[T, R](items: list[T], func: Callable[[T], R]) -> list[R]:
    return [func(item) for item in items]


def first[T](items: list[T]) -> T | None:
    return items[0] if items else None


ada: User = {"name": "Ada", "age": 36, "email": None}
print(request("GET", "/users"), apply([1, 2, 3], str), first(["x", "y"]))
print(get_type_hints(request))           # what FastAPI-style tools read
print(request(42, 99))                   # NOT enforced at runtime: still runs!
print(ada)
