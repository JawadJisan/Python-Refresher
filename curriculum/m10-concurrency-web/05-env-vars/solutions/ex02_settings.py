"""Exercise 2 · Fail fast on bad config"""

from dataclasses import dataclass, field

REQUIRED = ["LLM_API_KEY", "DATABASE_URL"]


@dataclass(frozen=True)
class Settings:
    llm_api_key: str = field(repr=False)
    database_url: str = field(repr=False)
    model: str = "claude-sonnet-5-5"
    port: int = 8000
    debug: bool = False


def load_settings(env):
    missing = sorted(name for name in REQUIRED if not env.get(name, "").strip())
    if missing:
        raise ValueError(f"Missing: {', '.join(missing)}")
    port_text = env.get("PORT", "8000")
    try:
        port = int(port_text)
    except ValueError:
        raise ValueError(f"PORT must be a number, got {port_text!r}") from None
    return Settings(
        llm_api_key=env["LLM_API_KEY"],
        database_url=env["DATABASE_URL"],
        model=env.get("MODEL", "claude-sonnet-5-5"),
        port=port,
        debug=env.get("DEBUG", "").strip().lower() in {"1", "true", "yes", "on"},
    )
