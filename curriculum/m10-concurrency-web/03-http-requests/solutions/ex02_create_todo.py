"""Exercise 2 · POST JSON with auth"""


def create_todo(session, base_url, token, title):
    if not title.strip():
        raise ValueError("title is required")
    r = session.post(
        f"{base_url}/todos",
        json={"title": title, "done": False},
        headers={"Authorization": f"Bearer {token}"},
        timeout=10,
    )
    r.raise_for_status()
    return r.json()["id"]
