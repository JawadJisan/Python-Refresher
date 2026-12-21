"""Exercise 2 · POST JSON with auth

Write `create_todo(session, base_url, token, title)` that creates a todo:

- POST to f"{base_url}/todos" with a JSON body {"title": title, "done": False}
  (use `json=`, not `data=`),
- sends the header {"Authorization": f"Bearer {token}"},
- uses timeout=10,
- raises requests.HTTPError on an error status,
- returns the new todo's "id" from the response body.

An empty or blank title should raise ValueError *before* any request is made.
"""

import requests


def create_todo(session, base_url, token, title):
    # TODO
    pass
